"""4교시 추가 실습: 3종 비정형 이미지(손글씨/모니터/수식교재) 전처리 및 OCR 비교."""

from pathlib import Path
import json
import cv2
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

# 이미지별 권장 전처리 설정
IMAGE_PROFILES = {
    "20261222_134936.jpg": {"type": "handwriting_table", "invert": False},
    "20261222_134832.jpg": {"type": "dark_screen_photo", "invert": True},
    "20261222_135019.jpg": {"type": "printed_math_book", "invert": False},
}


def read_image_unicode(path: Path) -> np.ndarray:
    """한글 경로 호환 OpenCV 이미지 로드 (BGR)."""
    data = np.frombuffer(path.read_bytes(), dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"이미지 디코딩 실패: {path}")
    return img


def preprocess_variants(bgr: np.ndarray, invert: bool = False) -> dict[str, tuple[np.ndarray, float | None]]:
    """Grayscale / Otsu / Adaptive 이진화 전처리 결과를 생성한다."""
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    if invert:
        # 다크모드 화면(어두운 배경 + 흰 글씨)은 반전해 밝은 배경 + 검은 글씨로 변환
        gray = cv2.bitwise_not(gray)

    # 1) Otsu 전역 이진화
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    otsu_val, otsu = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # 2) Adaptive 국소 이진화 (조명 불균일·교재 곡면 그림자·모눈종이 대응)
    adaptive = cv2.adaptiveThreshold(
        blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 25, 10
    )

    return {
        "gray": (gray, None),
        "otsu": (otsu, float(otsu_val)),
        "adaptive": (adaptive, None),
    }


def run_ocr(img: np.ndarray) -> tuple[str, str]:
    """RapidOCR 우선 실행, 미설치 시 not_run 반환."""
    try:
        from rapidocr_onnxruntime import RapidOCR
    except ImportError:
        return "not_run", ""

    engine = RapidOCR()
    res, _ = engine(img)
    if not res:
        return "empty_result", ""
    lines = [item[1] for item in res]
    return "completed", "\n".join(lines)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    summary = []

    for img_path in sorted(INPUT_DIR.glob("*.jpg")):
        profile = IMAGE_PROFILES.get(img_path.name, {"type": "unknown", "invert": False})
        bgr = read_image_unicode(img_path)
        variants = preprocess_variants(bgr, invert=profile["invert"])

        item_result = {
            "file": img_path.name,
            "type": profile["type"],
            "shape": list(bgr.shape),
            "invert_applied": profile["invert"],
            "results": {},
        }

        for mode, (proc_img, thresh_val) in variants.items():
            # 전처리 결과 이미지 저장 (설계서 첨부용)
            out_img = OUTPUT_DIR / f"{img_path.stem}_{mode}.png"
            cv2.imencode(".png", proc_img)[1].tofile(str(out_img))

            status, text = run_ocr(proc_img)
            item_result["results"][mode] = {
                "status": status,
                "threshold": thresh_val,
                "char_count": len(text),
                "text_preview": text[:300],
                "full_text": text,
            }

        summary.append(item_result)
        print(f"[완료] {img_path.name} ({profile['type']})")

    out_json = OUTPUT_DIR / "ocr_3images_result.json"
    out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n결과 저장 완료: {out_json}")


if __name__ == "__main__":
    main()