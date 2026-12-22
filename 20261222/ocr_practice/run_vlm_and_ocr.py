"""4교시 확장 실습: 기본 4종 + 현장 3종에 대한 RapidOCR vs Ollama(Qwen2.5-VL 7B) 비교."""

from pathlib import Path
from datetime import datetime, timezone
import base64
import hashlib
import json
import urllib.request
import uuid
import cv2
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
BASIC_OCR_DIR = BASE_DIR.parent / "practice_data" / "documents" / "ocr"
FIELD_INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output" / "vlm"

OLLAMA_URL = "http://localhost:11434/api/chat"
VLM_MODEL = "qwen2.5vl:7b"

BASIC_FILES = ["clean.png", "blur.png", "tilt.png", "noise.png"]
FIELD_FILES = [
    ("20261222_134936.jpg", "handwriting_table"),
    ("20261222_134832.jpg", "dark_screen_photo"),
    ("20261222_135019.jpg", "printed_math_book"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(cur[-1] + 1, prev[j] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def calc_cer(ref: str, hyp: str) -> float | None:
    if not ref:
        return None
    return round(edit_distance(ref, hyp) / len(ref), 4)


def load_image_b64(path: Path, max_side: int = 1600) -> str:
    """원본을 보존한 채 메모리에서만 축소하여 PNG base64 문자열로 인코딩한다."""
    data = np.frombuffer(path.read_bytes(), dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"이미지 디코딩 실패: {path}")
    h, w = img.shape[:2]
    if max(h, w) > max_side:
        scale = max_side / max(h, w)
        img = cv2.resize(img, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    ok, buf = cv2.imencode(".png", img)
    if not ok:
        raise RuntimeError("PNG 인코딩 실패")
    return base64.b64encode(buf.tobytes()).decode("utf-8")


def call_ollama_vlm(img_b64: str, prompt: str, json_mode: bool = False) -> str:
    """로컬 Ollama API(/api/chat)로 VLM 추론을 호출한다."""
    payload = {
        "model": VLM_MODEL,
        "stream": False,
        "options": {"temperature": 0.0},
        "messages": [
            {
                "role": "user",
                "content": prompt,
                "images": [img_b64],
            }
        ],
    }
    if json_mode:
        payload["format"] = "json"

    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return body["message"]["content"].strip()


def run_rapidocr(path: Path) -> str:
    from rapidocr_onnxruntime import RapidOCR

    engine = RapidOCR()
    data = np.frombuffer(path.read_bytes(), dtype=np.uint8)
    img = cv2.imdecode(data, cv2.IMREAD_COLOR)
    res, _ = engine(img)
    if not res:
        return ""
    return " ".join(item[1] for item in res).strip()


def evaluate_basic_samples() -> list[dict]:
    """기본 4종(clean/blur/tilt/noise)을 RapidOCR vs Qwen2.5-VL로 비교한다."""
    ref = (BASIC_OCR_DIR / "reference.txt").read_text(encoding="utf-8").strip()
    rows = []
    prompt = "Read the exact text in this image. Output ONLY the text with no explanation."

    for fname in BASIC_FILES:
        p = BASIC_OCR_DIR / fname
        rapid_text = " ".join(run_rapidocr(p).split())
        vlm_text = " ".join(call_ollama_vlm(load_image_b64(p), prompt).split())
        rows.append({
            "file": fname,
            "reference": ref,
            "rapidocr_text": rapid_text,
            "rapidocr_cer": calc_cer(ref, rapid_text),
            "vlm_text": vlm_text,
            "vlm_cer": calc_cer(ref, vlm_text),
        })
        print(f"[기본 4종] {fname} | RapidOCR='{rapid_text}' (CER={rows[-1]['rapidocr_cer']}) | VLM='{vlm_text}' (CER={rows[-1]['vlm_cer']})")
    return rows


def extract_field_vlm(path: Path, doc_type: str) -> dict:
    """현장 촬영본을 Markdown과 구조화 JSON 두 형식으로 추출한다."""
    img_b64 = load_image_b64(path, max_side=1600)
    digest = sha256_file(path)

    # 1) Markdown 추출
    md_prompt = (
        "이미지 속 문서의 내용을 빠짐없이 한국어/영어 원문 그대로 Markdown으로 정리해 주세요. "
        "표가 있으면 Markdown 표(| 열1 | 열2 |)로, 수식이 있으면 LaTeX($...$)로 복원하고, "
        "화면에 개인 DM 목록이나 키보드 같은 불필요한 배경이 있으면 제외하고 핵심 본문만 추출하세요."
    )
    md_text = call_ollama_vlm(img_b64, md_prompt, json_mode=False)
    md_path = OUTPUT_DIR / f"{path.stem}_vlm.md"
    md_path.write_text(md_text, encoding="utf-8")

    # 2) 구조화 JSON 추출 (팀원 스키마 준용)
    json_prompt = (
        "이미지 속 문서를 분석해 반드시 아래 JSON 스키마로만 출력하세요.\n"
        '{"title": "문서 제목", "sections": [{"section_id": "SEC-001", "title": "섹션 제목", '
        '"blocks": [{"block_id": "BLK-001-001", "type": "text|table|flowchart|equation", '
        '"text": "본문 또는 마크다운 표", "columns": [], "rows": []}]}]}\n'
        "추측해서 내용을 지어내지 말고 보이는 글자만 정확히 적으세요."
    )
    raw_json_str = call_ollama_vlm(img_b64, json_prompt, json_mode=True)
    try:
        parsed = json.loads(raw_json_str)
        schema_ok = "passed" if isinstance(parsed, dict) and "sections" in parsed else "failed"
    except json.JSONDecodeError:
        parsed = {"raw_output": raw_json_str}
        schema_ok = "failed"

    structured = {
        "document_id": f"DOC-{digest}",
        "run_id": str(uuid.uuid4()),
        "metadata": {
            "source_file": str(path.name),
            "source_sha256": digest,
            "doc_type": doc_type,
            "model": VLM_MODEL,
            "method": "VLM",
            "processed_at": datetime.now(timezone.utc).isoformat(),
            "schema_validation": schema_ok,
            "review_status": "review_required",
        },
        **parsed,
    }
    json_path = OUTPUT_DIR / f"{path.stem}_vlm_structured.json"
    json_path.write_text(json.dumps(structured, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[현장 VLM 완료] {path.name} -> {md_path.name}, {json_path.name} (schema={schema_ok})")
    return structured


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. 기본 예시 4종 평가
    basic_results = evaluate_basic_samples()
    (OUTPUT_DIR / "basic_4_comparison.json").write_text(
        json.dumps(basic_results, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # 2. 현장 촬영본 3종 VLM 추출 (Markdown + JSON)
    for fname, doc_type in FIELD_FILES:
        p = FIELD_INPUT_DIR / fname
        if p.exists():
            extract_field_vlm(p, doc_type)
        else:
            print(f"[건너뜀] 파일 없음: {p}")


if __name__ == "__main__":
    main()