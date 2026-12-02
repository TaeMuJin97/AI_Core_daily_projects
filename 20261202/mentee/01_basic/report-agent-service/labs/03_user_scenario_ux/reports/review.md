# 실습 03 결과 기록
- 실행 환경/사용 난이도: Windows 11 / CUDA venv(`.backendenv`) / `report_agent_lab` / `01_basic` (기본필수)
- 사용자 목적/수행한 작업: 개발자(작성자) 관점에서 일일업무보고서(DAILY_WORK) 신규 등록 → E5 인덱싱 → AI 검색 활용까지의 사용자 시나리오(US-01), 정상·실패/복구 흐름, 메뉴 구조(IA), Wireframe, API 매핑을 설계함
- 변경 파일/함수 및 이유: `reports/review.md` (설계 산출물 기록), `prompts/requirements.md` (실습 04 AI 구현 요구사항 반영). 설계 단계이므로 Python/JS 실행 코드는 변경하지 않음
- 입력과 출력/HTTP 상태/업무 상태: 설계 단계(`--live` 미실행). `docs/API_CONTRACT.md` 기준 등록 `201`, 조회·수정·삭제·인덱싱 `200`, 동시성 충돌 `409`, 범위 외 쓰기 `403`, 입력 오류 `422`, AI 업무 상태(`completed` / `insufficient_evidence` / `incomplete`) 매핑 완료
- 오류/미검증 범위 및 재검증 방법: 실습 03 자동 검사는 API 계약만 확인하며 실제 UI 동작·브라우저 렌더링·Live DB/LLM 연동은 미검증 상태. 실습 05~08에서 `run_lab --live` 및 브라우저 F12 Network 탭으로 수동·자동 재검증 예정
- 저장된 검증 파일: `outputs/lab_03_checks.json` (실습 03 실행 후 생성)

## User Scenario / Wireframe
| 항목 | 작성 내용 |
|---|---|
| Persona/상황 | 개발자(작성자, 교육용 가정) / 일일업무보고서(DAILY_WORK) 작성을 마치고 팀과 공유해 AI 검색에 바로 활용하려는 상황 |
| Goal | 신규 보고서를 DB에 저장하고, 명시적 E5 인덱싱을 완료해 Direct RAG 및 Agent 검색 근거로 활용 |
| 정상 흐름 | 보고서 관리 → 신규 등록 폼 입력(필수 details, overview 10~1,000자) → 저장(`POST /reports`, `201`, `pending`) → 상세 화면에서 인덱싱(`POST /reports/{id}/index`, `200`, `ready`/`embedding_fresh=true`) → RAG/AI Agent 화면에서 질문 전송 후 `completed` 및 `sources` 출처(`RPT-{id}`, `revision`) 확인 |
| 실패/복구 | ① 인덱싱 중 GPU/임베딩 오류: 보고서 원본은 보존하고 오류 안내 → `index-status` 재조회 후 해결 시 재인덱싱 ② 수정/인덱싱 충돌(`409`): 상세 재조회로 최신 `revision` 확인 후 재요청 ③ 네트워크 응답 미수신: 중복 저장 방지를 위해 자동 재시도 금지, 목록 재조회(`GET /reports`)로 실제 반영 여부 먼저 확인 |
| 화면·API 매핑 | 목록/검색(`GET /api/v1/reports`), 유형별 요약(`GET /api/v1/reports/summary`), 상세(`GET /api/v1/reports/{id}`), 등록(`POST /api/v1/reports`), 수정(`PUT /api/v1/reports/{id}`), 삭제(`DELETE /api/v1/reports/{id}?revision=`), 인덱싱(`POST /api/v1/reports/{id}/index`), Direct RAG(`POST /api/v1/rag/ask`), AI Agent(`POST /api/v1/agent/ask`) |
| 완료 조건 | 등록 `201` 및 실제 발급 `report_id`/`pending` 확인, 인덱싱 `200` 및 `ready`/`embedding_fresh=true` 확인, 수정 시 `revision` 증가 및 stale `revision` `409` 방어, 기존 원본(`editable=false`) 수정·삭제·인덱싱 비활성화, RAG 응답의 `sources` ID·`revision` 일치 |

Wireframe(텍스트/손그림 설명):
- 상단 바: [보고서 관리] [RAG / AI Agent] 두 개 메뉴 탭 + 현재 실행 모드 표시(LIVE HTTP / FIXTURE)
- [보고서 관리] 영역:
  - 상단 검색바: 유형(Category) 필터 드롭다운 | 제목 키워드 입력 | [조회] | [신규 등록]
  - 유형별 요약 바: 6종 보고서 등록 건수 및 Fresh 건수 표시
  - 중앙 목록 테이블: ID | 유형 | 제목 | Revision | Index Status | Fresh 여부
  - 우측/하단 상세·편집 패널: 본문(`content`), 개요(`overview`), 유형별 `details` 입력·표시 + [저장] [수정] [인덱싱] [삭제] 버튼 (`editable=false` 문서는 쓰기 버튼 비활성화)
- [RAG / AI Agent] 영역:
  - 상단 설정: 실행 모드 선택(Direct RAG / AI Agent) + Category 필터(전체는 null)
  - 질문 입력창 + [전송] 버튼
  - 하단 결과 패널: 업무 상태(`status`) | 답변(`answer`, `textContent` 안전 출력) | RAG 출처(`sources`) | 실행 요약(`tool_trace`) | SQL 정형 결과(`tool_results`) | 서버 지연 시간(`latency_ms`)