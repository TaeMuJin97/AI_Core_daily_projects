# 실습 05 결과 기록
- 실행 환경/사용 난이도: Windows 11 / CUDA venv(`.backendenv`) / 로컬 FastAPI(`http://127.0.0.1:8000`) / `01_basic` (기본필수)
- 사용자 목적/수행한 작업: Vanilla JS 기반 Frontend UI와 백엔드 Report CRUD API를 연동하기 위해 공통 HTTP 요청 함수(`requestJSON`)와 폼 직렬화 함수(`collectDraft`)를 구현하고, 브라우저 F12 Network 탭에서 목록·등록·상세·수정·인덱싱·삭제 동작을 검증함
- 변경 파일/함수 및 이유: `app/static/app.js` — `requestJSON`(D33-UI-01: Same-Origin Fetch, JSON 파싱, HTTP/네트워크 오류 분리 및 안전 메시지 매핑), `collectDraft`(D33-UI-02: 선택 유형별 `DETAIL_FIELDS` 기반 `ReportDraft` JSON 구성). 기존 DOM 렌더러 및 보호 파일은 유지함
- 입력과 출력/HTTP 상태/업무 상태: `GET /api/v1/reports` 및 `/summary`(`200`), 신규 보고서 `POST /api/v1/reports`(`201`, `revision=1`, `pending`, `embedding_fresh=false`), `POST /api/v1/reports/{id}/index`(`200`, `ready`, `embedding_fresh=true`), `PUT /api/v1/reports/{id}`(`200`, `revision=2`, `pending`), `DELETE /api/v1/reports/{id}`(`200`, `deleted=true`) 확인. 기존 원본(`editable=false`)은 쓰기 버튼 비활성화 확인
- 오류/미검증 범위 및 재검증 방법: `run_lab 05 --live`는 정적 파일 서빙과 목록 조회만 자동 검사하므로 CRUD 쓰기·삭제·인덱싱은 브라우저에서 수동 확인함. AI 질문 연동(`askEndpoint`, D33-UI-03) 및 Direct RAG/Agent 결과 시각화는 실습 06~07에서 구현·검증 예정
- 저장된 검증 파일: `outputs/lab_05_checks.json`, `outputs/lab_05_live.json`