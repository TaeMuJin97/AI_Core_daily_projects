"""PDF 유형(Vector / Image / Hybrid) 판별, 격리 및 파싱 스크립트."""

import json
import os
import shutil
from pathlib import Path

import pymupdf  # PyMuPDF

# 스크립트 위치 기준 경로 설정
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "data" / "input"
OUTPUT_DIR = BASE_DIR / "data" / "output"
HYBRID_DIR = BASE_DIR / "data" / "hybrid"

# 한 페이지에 이 글자 수 이상 텍스트가 있으면 '텍스트(벡터) 페이지'로 간주
TEXT_THRESHOLD = 20


def classify_pdf(doc: pymupdf.Document) -> tuple[str, dict]:
    """페이지별 텍스트/이미지 유무를 조사해 vector / image / hybrid를 판별한다."""
    text_pages = []
    image_only_pages = []
    empty_pages = []

    for page in doc:
        page_num = page.number + 1
        text = page.get_text("text").strip()
        has_images = len(page.get_images(full=True)) > 0

        if len(text) >= TEXT_THRESHOLD:
            text_pages.append(page_num)
        elif has_images:
            image_only_pages.append(page_num)
        else:
            empty_pages.append(page_num)

    if text_pages and image_only_pages:
        pdf_type = "hybrid"
    elif image_only_pages and not text_pages:
        pdf_type = "image"
    else:
        pdf_type = "vector"

    summary = {
        "total_pages": len(doc),
        "text_pages_count": len(text_pages),
        "image_only_pages_count": len(image_only_pages),
        "empty_pages_count": len(empty_pages),
        "image_only_pages_sample": image_only_pages[:10],
    }
    return pdf_type, summary


def ocr_single_page(page: pymupdf.Page, lang: str = "kor+eng") -> tuple[str, str]:
    """단일 PDF 페이지를 이미지로 렌더링해 OCR을 시도한다. (method, text) 반환."""
    try:
        import pytesseract
        from PIL import Image
    except ImportError:
        return "ocr_unavailable", ""

    tesseract_cmd = os.getenv("TESSERACT_CMD")
    if tesseract_cmd:
        pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

    try:
        pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2))
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        text = pytesseract.image_to_string(img, lang=lang).strip()
        return "ocr", text
    except Exception as e:
        return f"ocr_failed: {type(e).__name__}", ""


def parse_vector_pdf(doc: pymupdf.Document) -> list[dict]:
    """벡터 PDF의 페이지별 텍스트를 추출한다."""
    pages = []
    for page in doc:
        pages.append(
            {
                "page": page.number + 1,
                "method": "vector",
                "content": page.get_text("text"),
            }
        )
    return pages


def parse_image_pdf_with_ocr(
    doc: pymupdf.Document, lang: str = "kor+eng"
) -> list[dict]:
    """이미지(스캔) PDF 전체를 OCR로 추출한다."""
    pages = []
    for page in doc:
        method, text = ocr_single_page(page, lang=lang)
        pages.append({"page": page.number + 1, "method": method, "content": text})
    return pages


def parse_hybrid_pdf(doc: pymupdf.Document, lang: str = "kor+eng") -> list[dict]:
    """복합 PDF를 페이지 단위로 분기해 벡터 추출과 OCR을 혼합 적용한다."""
    pages = []
    for page in doc:
        page_num = page.number + 1
        raw_text = page.get_text("text")
        has_images = len(page.get_images(full=True)) > 0

        if len(raw_text.strip()) >= TEXT_THRESHOLD:
            pages.append({"page": page_num, "method": "vector", "content": raw_text})
        elif has_images:
            method, ocr_text = ocr_single_page(page, lang=lang)
            pages.append({"page": page_num, "method": method, "content": ocr_text})
        else:
            pages.append({"page": page_num, "method": "empty", "content": ""})
    return pages


def process_pdf(pdf_path: Path) -> None:
    print(f"\n[처리 시작] {pdf_path.name}")
    with pymupdf.open(pdf_path) as doc:
        if doc.needs_pass:
            print(f"  -> 암호화된 PDF이므로 건너뜁니다: {pdf_path.name}")
            return

        pdf_type, summary = classify_pdf(doc)
        print(f"  -> 판별 결과: {pdf_type.upper()} | {summary}")

        # 4. 복합(Hybrid) PDF: 별도 폴더에 격리 기록 후 페이지별 혼합 파싱 진행
        if pdf_type == "hybrid":
            HYBRID_DIR.mkdir(parents=True, exist_ok=True)
            dest_pdf = HYBRID_DIR / pdf_path.name
            shutil.copy2(pdf_path, dest_pdf)

            meta_path = HYBRID_DIR / f"{pdf_path.stem}_hybrid_info.json"
            meta = {
                "file_name": pdf_path.name,
                "pdf_type": "hybrid",
                "status": "quarantined_and_parsed",
                "summary": summary,
            }
            meta_path.write_text(
                json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            print(f"  -> [격리 완료] {dest_pdf}")

            pages = parse_hybrid_pdf(doc)
        elif pdf_type == "image":
            pages = parse_image_pdf_with_ocr(doc)
        else:
            pages = parse_vector_pdf(doc)

        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / f"{pdf_path.stem}.json"
        result = {
            "file_name": pdf_path.name,
            "pdf_type": pdf_type,
            "summary": summary,
            "pages": pages,
        }
        out_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"  -> [파싱 완료] {out_path} (총 {len(pages)}페이지)")


def main() -> None:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    HYBRID_DIR.mkdir(parents=True, exist_ok=True)

    pdf_files = sorted(INPUT_DIR.glob("*.pdf"))
    if not pdf_files:
        print(f"입력 폴더에 PDF 파일이 없습니다: {INPUT_DIR}")
        return

    for pdf_path in pdf_files:
        process_pdf(pdf_path)


if __name__ == "__main__":
    main()
