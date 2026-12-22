# 4교시 비정형 데이터 OCR 전처리 및 로컬 VLM 인식 비교 보고서

## 1. 개요 및 실행 환경
- **목적:**
  1. 기본 비교 예시 4종(`clean`, `blur`, `tilt`, `noise`)에서 열화 조건별 일반 OCR과 로컬 VLM의 인식 정확도(CER)를 정량 비교함.
  2. 현장 촬영본 3종(다크모드 모니터, 손글씨·표, 수식 교재)에 대해 **OpenCV 전처리 + 일반 OCR(`RapidOCR`)**과 **로컬 VLM(`Ollama` + `qwen2.5vl:7b`)**의 문맥·레이아웃·표 구조 복원 성능을 비교 검증함.
- **실행 환경:** Python (`.backendenv`), `OpenCV`, `RapidOCR (rapidocr-onnxruntime)`, `Ollama 0.40.25` (`qwen2.5vl:7b`)
- **적용 원칙:** OCR/VLM 추출 결과는 원문 대조 및 사람 검수 전까지 검색용 본문(Chunk)에 자동 병합하지 않으며, 모든 산출물은 `review_status: "review_required"` 상태로 관리함.

---

## 2. 기본 예시 4종 열화 조건별 OCR vs VLM 비교 (`reference.txt`: `TRAIN SET 1200`)

| 조건 | 원본 이미지 | 기준 문자열 | RapidOCR 결과 | RapidOCR CER | VLM (`qwen2.5vl:7b`) 결과 | VLM CER |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Clean (선명)** | <img src="./assets/clean.png" width="200"> | `TRAIN SET 1200` | `SET TRAIN 1200` | `0.5714` | `TRAIN SET 1200` | **`0.0`** |
| **Blur (흐림)** | <img src="./assets/blur.png" width="200"> | `TRAIN SET 1200` | `TRAIN S SET1 1200` | `0.2143` | `TRAIN SET 1200` | **`0.0`** |
| **Tilt (기울임)** | <img src="./assets/tilt.png" width="200"> | `TRAIN SET 1200` | `1200 SET TRAIN` | `0.7143` | `TRAIN SET 1200` | **`0.0`** |
| **Noise (잡음)** | <img src="./assets/noise.png" width="200"> | `TRAIN SET 1200` | `TRAIN SET1200` | `0.0714` | `TRAIN SET 1200` | **`0.0`** |

### 핵심 분석
- **RapidOCR의 읽기 순서(Reading Order) 오류:** 선명한 이미지(`clean.png`)와 기울어진 이미지(`tilt.png`)에서도 글자 자체는 읽었으나, 박스 정렬 순서가 뒤바뀌어(`SET TRAIN 1200`, `1200 SET TRAIN`) CER이 각각 `0.5714`, `0.7143`으로 급등함.
- **로컬 VLM의 강건성:** `qwen2.5vl:7b`는 흐림·기울임·잡음 4가지 열화 조건 모두에서 문맥과 좌→우 읽기 순서를 유지하며 **전 항목 CER `0.0` (100% 일치)**을 달성함.

---

## 3. 현장 촬영본 3종 OpenCV 전처리 및 RapidOCR 정량 결과

| 파일명 | 문서 유형 | 해상도 (H×W×C) | 반전(Invert) | Otsu 임계값 | RapidOCR 문자 수 (`gray`/`otsu`/`adaptive`) | VLM 구조화 (`schema_validation`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `20261222_134832.jpg` | 다크모드 모니터 촬영본 | 4000×2252×3 | 적용 (`True`) | `147.0` | `255` / `535` / `371` | `passed` (`review_required`) |
| `20261222_134936.jpg` | 손글씨 필기·표·순서도 | 4000×2252×3 | 미적용 (`False`) | `128.0` | `139` / `168` / `156` | `passed` (`review_required`) |
| `20261222_135019.jpg` | 인쇄 교재 (한글+수식+그래프) | 4000×2252×3 | 미적용 (`False`) | `149.0` | `129` / `51` / `235` | `passed` (`review_required`) |

### ① 다크모드 모니터 촬영본 (`20261222_134832.jpg`)
*(개인정보 보호를 위해 좌측 슬랙 DM 실명 영역을 제외한 본문 ROI 크롭 이미지로 첨부)*

| Grayscale (반전·크롭) | Otsu (`threshold=147.0`) | Adaptive |
| :---: | :---: | :---: |
| <img src="./assets/20261222_134832_gray_cropped.png" width="220"> | <img src="./assets/20261222_134832_otsu_cropped.png" width="220"> | <img src="./assets/20261222_134832_adaptive_cropped.png" width="220"> |

- **관찰:** 어두운 배경에 흰 글씨인 다크모드 화면은 색상 반전 후 `Otsu` 적용 시 대비가 가장 뚜렷해짐(`255 → 535자`). 다만 화면 외곽 UI와 개인정보가 함께 촬영되므로 ROI 크롭 전처리가 필수적임.

### ② 손글씨 필기·표·순서도 (`20261222_134936.jpg`)
| Grayscale | Otsu (`threshold=128.0`) | Adaptive |
| :---: | :---: | :---: |
| <img src="./assets/20261222_134936_gray.png" width="220"> | <img src="./assets/20261222_134936_otsu.png" width="220"> | <img src="./assets/20261222_134936_adaptive.png" width="220"> |

- **관찰:** `Adaptive` 이진화가 모눈종이 격자선과 배경 그림자를 억제하는 데 가장 유리했으나, 일반 OCR(`RapidOCR`)은 손글씨 한글과 3열 표·순서도 구조를 복원하지 못하고 영문 키워드 일부만 파편 인식함.

### ③ 인쇄 교재 · 수식 및 그래프 (`20261222_135019.jpg`)
| Grayscale | Otsu (`threshold=149.0`) | Adaptive |
| :---: | :---: | :---: |
| <img src="./assets/20261222_135019_gray.png" width="220"> | <img src="./assets/20261222_135019_otsu.png" width="220"> | <img src="./assets/20261222_135019_adaptive.png" width="220"> |

- **관찰:** 책장 곡면 그림자로 인해 전역 임계값인 **`Otsu`는 페이지 절반이 검게 손실(`51자`)**된 반면, 국소 임계값인 **`Adaptive`는 그림자를 제거하고 본문과 수식을 선명하게 복원(`235자`)**함.

---

## 4. 일반 OCR vs 로컬 VLM(`qwen2.5vl:7b`) 종합 비교

| 비교 항목 | 일반 OCR (`RapidOCR` 기본 모델) | 로컬 VLM (`Ollama` + `qwen2.5vl:7b`) |
| :--- | :--- | :--- |
| **기본 4종 평균 정확도** | 읽기 순서 오류로 CER `0.0714 ~ 0.7143` | 4종 모두 **CER `0.0`** |
| **한글·손글씨 문맥 이해** | 중문·영문 기본 모델 한계로 한글이 한자·기호로 깨짐 | 문맥 기반으로 한글 본문 및 손글씨 대부분 복원 |
| **구조화 (표·순서도·수식)** | 줄 단위 평문 출력, 표·순서도 구조 유실 | Markdown 표 및 JSON 스키마(`section_id`, `block_id`) 3종 모두 `passed` |
| **주요 한계 및 주의점** | 인식 실패가 명백하게 드러남 | 문맥 추론으로 인한 **부분 오독·행 누락(환각)** 가능 → 사람 검수(`review_required`) 필수 |

---

## 5. 결론 및 하이브리드 전처리 아키텍처 제안
1. **전처리 선택 기준:** 균일 조명의 고대비 문서는 `Otsu`가 유효하나, 곡면 그림자·모눈 배경이 있는 현장 촬영본은 `Adaptive` 국소 이진화를 기본으로 적용함. 다크모드 화면은 ROI 크롭(개인정보 차단)과 색상 반전을 선행함.
2. **단계적 파싱 라우팅:**
   - **텍스트층 있는 PDF:** `PyMuPDF` 직접 추출 (고속·무손실)
   - **단순 인쇄 스캔본:** 한국어 특화 OCR (`Tesseract kor+eng` 또는 `korean_PP-OCR`)
   - **손글씨·복합 표·수식·열화 이미지:** 로컬 VLM(`Qwen2.5-VL 7B`)으로 Markdown + 구조화 JSON 추출 후 `review_required` 단계에서 사람 원문 대조를 거쳐 최종 적재함.