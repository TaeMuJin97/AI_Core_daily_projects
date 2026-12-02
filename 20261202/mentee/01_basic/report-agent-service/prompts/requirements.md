# 요구사항 (Day 33 · 01_basic)

## 1. 업무 목적 및 대상 시나리오
- 기존 FastAPI 백엔드(보고서 CRUD, E5 인덱싱, Direct RAG, 5-Tool Agent)에 연결되는 단순 업무 창구 구현
- 대표 시나리오(US-01): 개발자가 일일업무보고서(DAILY_WORK)를 신규 등록(`pending`) → 명시적 E5 인덱싱(`ready` / `embedding_fresh=true`) → 수정(`revision` 증가) → 삭제하고, Direct RAG 및 AI Agent 결과를 화면에서 확인
- 메뉴 구조: `보고서 관리`(목록·요약·상세·등록·수정·삭제·인덱싱), `RAG / AI Agent`(모드 선택·질문·답변·출처·Trace·SQL 결과)

## 2. 기술 및 변경 범위 제약
- HTML, CSS, Vanilla JavaScript만 사용 (React, npm, 외부 패키지 도입 금지)
- 제공된 단순 UI 스타일과 DOM 렌더러(`renderSources`, `renderTrace`, `renderToolResults` 등) 유지
- 허용 변경 파일: `app/static/app.js`의 TODO 3개 함수만 단계별 구현 (`index.html`, `styles.css`는 필요 시 최소 문구만 조정)
- 수정 금지: `app/main.py`, `agent.py`, `validator.py`, SQL 보호 로직, `tests/`, 기준 해시 (`.env`, 실제 DB 데이터, `outputs/` 외부 공유 금지)

## 3. 함수별 구현 요구사항 (`app/static/app.js`)
- **[실습 05 · D33-UI-01] `requestJSON(url, method="GET", payload)`**
  - Same-Origin 상대 URL로 `fetch()` 요청 (`Accept: application/json`, payload 존재 시 `Content-Type: application/json` 및 `JSON.stringify`)
  - 응답 헤더 `X-Day33-Mode === "fixture"` 여부를 `#mode`에 구분 표시
  - 네트워크 오류 / JSON 파싱 오류 / `!response.ok`(HTTP 4xx·5xx `error.code`, 허용된 `reason`)를 구분해 `UiError`로 처리
  - 저장·삭제 응답 미수신 시 자동 재시도 금지 (목록 재조회로 실제 반영 여부 확인), API Key·원본 traceback 노출 금지
- **[실습 05 · D33-UI-02] `collectDraft()`**
  - `#draft-category` 기준 `DETAIL_FIELDS[category_code]`의 각 키를 `#field-<key>`에서 trim해 `details` 구성
  - `{category_code, title, author, content, overview, details}` 반환 (`revision`은 호출자 submit 핸들러에서 추가)
- **[실습 06 · D33-UI-03] `askEndpoint(mode)`**
  - `mode === "rag"`이면 `"/api/v1/rag/ask"`, `mode === "agent"`이면 `"/api/v1/agent/ask"` 반환

## 4. 완료 조건 (Acceptance Criteria)
- `python -m tools.check_changes` 보호 파일 무결성 검사 통과
- `0`과 `false` 값 보존, `textContent` 기반 안전 렌더링, 기존 원본(`editable=false`) 쓰기 버튼 비활성화 유지
- HTTP 200과 업무 상태(`completed`, `insufficient_evidence`, `incomplete`)를 화면에서 구분 표시
- Fixture 검사(`run_lab 05`, `06`) 통과 후 브라우저 F12 Network 탭 및 Live HTTP 검증으로 실제 동작 대조