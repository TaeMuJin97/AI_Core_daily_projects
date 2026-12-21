# 🚀 AI Core Engineer Daily Projects

매일 진행하는 AI · 딥러닝 · 백엔드 · RAG · AI Agent 실습 코드와 개념 주석, 실험 결과를 기록하는 통합 아카이브입니다.

---

## ⭐ 주요 프로젝트 (별도 레포지토리)

| 구분 | 기간 | 프로젝트명 | 핵심 스택 및 내용 | 레포지토리 |
| :--- | :--- | :--- | :--- | :--- |
| **일일 프로젝트 1** | 2026-11-20 (Day 25) | **보고서 처리 Agent** | SRS·ERD(10테이블)·FastAPI 계층형 CRUD·`E5-small` Hybrid Search·LLM 요약 Action Router | [🔗 report-agent-project](https://github.com/TaeMuJin97/report-agent-project) |
| **일일 프로젝트 2** | 2026-11-27 (Day 30) | **LangChain 기술보고서 Agent** | `Day30_SRS_v1.0` 기반 Read-only RAG + Tool Calling Agent·Structured Output·단계별 검증 | [🔗 langchain-report-assistant](https://github.com/TaeMuJin97/langchain-report-assistant) |
| **1차 팀 프로젝트** | 2026-12-04 ~ 12-17 | **FinScope AI (재무제표 분석 Agent)** | 4인 팀 D파트(Agent·BE)·OpenAPI 3.1 계약·Pydantic v2 38종·4-Tool QueryPlan(45s 제한)·LLM-first Router & 서버 검증·회귀 테스트 321 passed | [🔗 finscope-agent](https://github.com/TaeMuJin97/finscope-agent) |
| **2차 팀 프로젝트** | 2027-01-19 ~ 03-04 | *(진행 예정)* | AI Agent End-to-End 종합 팀 프로젝트 | *(레포 개설 후 링크 추가)* |

---

## 🗺️ 전체 학습 로드맵 요약

| Part | 기간 | 핵심 주제 | 주요 키워드 |
| :--- | :--- | :--- | :--- |
| **Part 1** | Day 01 ~ 08 | Python · 정형 데이터 · 머신러닝 | `Python`, `NumPy/Pandas`, `Scikit-learn`, `XGBoost`, `Pipeline`, `K-Means` |
| **Part 2** | Day 09 ~ 16 | 딥러닝 · 컴퓨터 비전 · 엣지 배포 | `PyTorch`, `CUDA`, `CNN/RNN/Transformer`, `YOLO`, `ByteTrack`, `OCR/VLM`, `TensorRT` |
| **Part 3** | Day 17 ~ 28 | 백엔드 · LLM 제어 · RAG · 평가 | `FastAPI`, `PostgreSQL`, `pgvector`, `E5-small`, `Cross-Encoder`, `LCEL`, `Evaluation` |
| **Part 4** | Day 29 ~ 33 | AI Agent · 5-Tool 제어 · 서비스 통합 | `Tool Calling`, `create_agent`, `RequestScope`, `Execution Ledger`, `CRUD/Indexing`, `Vanilla JS` |
| **[2학기] Part 5** | Day 01 ~ 05 | 데이터 엔지니어링 · ETL · AI 인프라 | `Statistics`, `Data Acquisition`, `Data Profiling`, `Quality Gate`, `ETL`, `Infra` |

---

## 📂 Part별 일자 학습 아카이브 (클릭하여 펼치기)

<details>
<summary><b>Part 1. Python · ML (Day 01 ~ 08)</b> — 기초 엔지니어링 · 정형 데이터 분석 · 고전 ML 파이프라인</summary>

- **[Day 01 (2026-10-19)](./20261019/)**: 과정 OT, VS Code·Python·가상환경 구성 및 Git 기초
- **[Day 02 (2026-10-20)](./20261020/)**: Python 조건문·반복문, 디버깅 기초, 함수와 스코프
- **[Day 03 (2026-10-21)](./20261021/)**: NumPy 배열 연산과 Pandas 정제·집계 기초
- **[Day 04 (2026-10-22)](./20261022/)**: NumPy/Pandas 심화 및 Matplotlib 시각화, CSV·JSON 처리
- **[Day 05 (2026-10-23)](./20261023/)**: 머신러닝 문제정의, 전처리 Pipeline 및 데이터 분할
  - [💬 팀원 피드백 및 리뷰 기록](https://github.com/TaeMuJin97/20261023_07project) *(보존 레포)*
- **[Day 06 (2026-10-26)](./20261026/)**: 선형·로지스틱 회귀, KNN 회귀·분류 및 하이퍼파라미터 비교
  - [💬 팀원 피드백 및 리뷰 기록](https://github.com/TaeMuJin97/20261026_07project) *(보존 레포)*
- **[Day 07 (2026-10-27)](./20261027/)**: Decision Tree, Random Forest, XGBoost와 과적합 제어
  - [💬 팀원 피드백 및 리뷰 기록](https://github.com/TaeMuJin97/20261027_project) *(보존 레포)*
- **[Day 08 (2026-10-28)](./20261028/)**: 평가지표(Accuracy~ROC), 교차검증, 특성설계 및 K-Means 군집화
  - [💬 팀원 피드백 및 리뷰 기록](https://github.com/TaeMuJin97/20261028_project) *(보존 레포)*

</details>

<details>
<summary><b>Part 2. DL & CV (Day 09 ~ 16)</b> — PyTorch 코어 · YOLO/ByteTrack · OCR/VLM · 엣지 배포</summary>

- **[Day 09 (2026-10-29)](./20261029/)**: GPU(CUDA) Tensor, Autograd 역전파, 기본 ANN 학습 루프 구현
  - [💬 팀원 피드백 및 리뷰 기록](https://github.com/TaeMuJin97/20261029_project) *(보존 레포)*
- **[Day 10 (2026-10-30)](./20261030/)**: Optimizer(SGD, AdamW), Learning Rate Scheduler, 과적합 정규화(Dropout, BatchNorm, Early Stopping)
  - **주요 학습 내용**: Optimizer 갱신 규칙 비교, ReduceLROnPlateau 스케줄러 연동, Early Stopping best 모델 복원 구현
- **[Day 11 (2026-11-02)](./20261102/)**: 딥러닝 핵심 아키텍처 및 CNN·이미지 학습
  - **주요 학습 내용**: 이미지 Tensor, 합성곱(Conv2d), Pooling, ImageFolder/Transforms 증강, CNN 학습 및 전이학습(Freeze/Fine-tuning)
- **[Day 11-2 (2026-11-03)](./20261103/)**: 시퀀스 아키텍처 심화 (RNN·LSTM·Transformer)
  - **주요 학습 내용**: Sequence Tensor, RNN·LSTM 게이트 메커니즘, Autoencoder 이상 탐지, Attention 및 Transformer Encoder 아키텍처 비교
- **[Day 13 (2026-11-04)](./20261104/)**: 객체 탐지(Object Detection) 기초와 Bounding Box 및 IoU/NMS
  - **주요 학습 내용**: xyxy/xywh 좌표계 변환, IoU(Intersection over Union) 수동 계산, NMS(Non-Maximum Suppression) 후처리 로직 구현
- **[Day 14 (2026-11-05)](./20261105/)**: YOLO 객체 탐지 모델 학습 및 추론 파이프라인
  - **주요 학습 내용**: dataset.yaml 데이터 계약 설정, Ultralytics YOLO 1-Epoch Smoke Test 학습, model.predict 결과 파싱 및 시각화
- **[Day 15 (2026-11-06)](./20261106/)**: 다중 객체 추적(MOT: Multi-Object Tracking)과 모델 산출물 자동화
  - **주요 학습 내용**: ByteTrack 알고리즘을 활용한 동영상 스트림 `model.track()` 연동, Track ID 유지 궤적 추적, 모델 평가 지표 및 Grad-CAM 시각화 자동화 파이프라인 구축
- **[Day 16 (2026-11-09)](./20261109/)**: OCR 문서 전처리부터 VLM 질의응답 및 엣지 배포 설계
  - **주요 학습 내용**: OpenCV Grayscale/Otsu 이진화/원근 보정, Tesseract OCR 단어별 Box·신뢰도 추출, 정규표현식을 활용한 JSON 구조화 및 업무 규칙 검증, VLM 멀티모달 대화 템플릿 처리 및 OCR-VLM 근거(Grounding) 대조, TensorRT-Jetson-DeepStream 엣지 배포 아키텍처 설계

</details>

<details>
<summary><b>Part 3. Backend · LLM · RAG (Day 17 ~ 28)</b> — PostgreSQL/FastAPI · LLM 제어 · pgvector · LangChain RAG/Reranking · Evaluation</summary>

- **[Day 17 (2026-11-10)](./20261110/)**: FastAPI 백엔드 기초 및 RESTful API 라우팅·Pydantic 스키마 설계
  - **주요 학습 내용**: FastAPI 엔드포인트 구성, Path/Query 파라미터 및 Request Body 검증, Pydantic 기반 입출력 데이터 계약(Contract) 및 예외 처리 구현
- **[Day 18 (2026-11-11)](./20261111/)**: 관계형 데이터베이스(PostgreSQL) 연동 및 SQLAlchemy ORM 파이프라인
  - **주요 학습 내용**: PostgreSQL 테이블 설계, SQLAlchemy 세션 관리 및 CRUD 트랜잭션 처리, FastAPI 의존성 주입(`Depends`)을 활용한 DB 연동 아키텍처 구현
- **[Day 19 (2026-11-12)](./20261112/)**: 백엔드 서비스 패키징, 환경변수 분리 및 AI 추론 API 서버 통합
  - **주요 학습 내용**: `.env` 설정 분리, 서비스 계층과 라우터 분리 아키텍처, AI 모델 추론 결과의 DB 적재 및 상태 코드 제어
- **[Day 20 (2026-11-13)](./20261113/)**: LLM 동작 원리(Tokenization·Context Window) 및 생성 파라미터 기초
  - **주요 학습 내용**: Subword Tokenizer 분할 원리, Context Window 한계와 Attention 메커니즘 이해, Temperature/Top-p 샘플링에 따른 출력 분포 및 환각(Hallucination) 발생 원인 분석
- **[Day 21 (2026-11-16)](./20261116/)**: Prompt Engineering·Context 예산 관리 및 출력 검증·제한된 재시도 파이프라인 (`AI 지식 답변 생성기 v1`)
  - **주요 학습 내용**: `string.Template` 기반 6요소 프롬프트 안전 조립, Zero/Few-shot 예제 오염 분리(`ID 901`), 작업 분해와 정보 부족(`insufficient_context`) 기준 정의, Context Window 토큰 예산(`margin=256`) 계산, Pydantic(`strict=True`) 기반 3단계 출력 검증기 및 최대 2회 제한 재시도(Bounded Retry) 제어, Dev(`D01~D03`)/Holdout(`H01~H03`) 분리 A/B 평가 구축
  - [📄 Day 21 아키텍처 설계 및 회고록 (ARCHITECTURE_NOTES.md)](./20261116/ARCHITECTURE_NOTES.md)
- **[Day 22 (2026-11-17)](./20261117/)**: 프로덕션 LLM API 클라이언트 설계 및 운영 제어 파이프라인 (`AI 지식 답변 생성기 v2`)
  - **주요 학습 내용**: `.env` 환경변수 분리 및 OpenAI Responses API 연결, `WireAnswer`(`text.format`) 서버 스키마와 `response_gate`(거절·미완료·빈 출력 분리), SSE 스트리밍 수신 및 TTFT(`first_text_ms`) 단조 시계 측정, HTTP 401/403/429(`quota` vs `rate_limit`) 오류 분류와 2차원 제한 재시도(`2×2=4`), `Decimal` 기반 캐시·일반 토큰 분리 비용 정산, SHA-256 조건부 캐시 키와 사람 승인 기반 `Response Cache`(`checkpoint_cache`), 명시적 모델 라우팅(`fast`/`quality`) 및 `H01~H03` 통합 회귀 검증
  - [📄 Day 22 아키텍처 설계 및 회고록 (ARCHITECTURE_NOTES.md)](./20261117/ARCHITECTURE_NOTES.md)
- **[Day 23 (2026-11-18)](./20261118/)**: Embedding 및 PostgreSQL `pgvector` 기반 Semantic Search Retriever 구축
  - **주요 학습 내용**: 비대칭 검색(Asymmetric Search) 및 사전 준비(Ingest)·질문 요청(Query) 경로 분리, Dot Product·Cosine Similarity/Distance(`<=>`)·L2 Distance 수학적 비교 및 영벡터·`NaN` 무결성 검증, `intfloat/multilingual-e5-small`(`384차원`) 모델 로드 및 `query:`·`passage:` 접두어 계약 적용, Windows 11 PostgreSQL 18.6 환경 `pgvector v0.8.7` 서버 확장 빌드 및 `register_vector` 연동, `day23_search_docs` 스키마 설계·Metadata 필터 Top-k 조회, Exact Search 기준선과 HNSW 인덱스 실행 계획(`EXPLAIN`) 비교 및 Retrieval 결과 정성평가(`empty`·`error`·`irrelevant` 분리)
  - [📄 Day 23 아키텍처 설계 및 회고록 (ARCHITECTURE_NOTES.md)](./20261118/ARCHITECTURE_NOTES.md)
- **[Day 24 (2026-11-19)](./20261119/)**: Document Parsing · Chunking · Indexing Pipeline 구축
  - **주요 학습 내용**: 원본 파일 보존 및 Manifest(`raw_sha256`) 추적, TXT(UTF-8)·Markdown(Heading Path)·HTML(`BeautifulSoup` `main`/표)·PDF(`pypdf`·`needs_ocr` 보류) 파싱, `NFC` vs `NFKC` 정규화와 의미 보존 정제(`clean_prose`), Character/Structure-aware Chunking 및 `E5-small`(`passage:`) 토큰 한도 검사, Span·Coverage 구간 병합·중복 검증, 결정적 `chunk_id`·Metadata Filter(`WHERE`) 및 `pgvector` `staging → ready → publish` 트랜잭션 버전 전환(`citation_id` 매핑)
  - [📄 Day 24 아키텍처 설계 및 회고록 (ARCHITECTURE_NOTES.md)](./20261119/ARCHITECTURE_NOTES.md)
- **[Day 25 (2026-11-20)](./20261120/)**: 보고서 처리 Agent 개인 일일 프로젝트 (`SRS · ERD · API`)
  - **주요 학습 내용**: SRS·ERD(10개 테이블·73개 컬럼)·API 명세서 기반 DB 우선 구축(`schema.sql`·`seed.sql` 6종 180건·Prompt 버전 60건), FastAPI 계층형 아키텍처(Router–Service–Repository–Integration)와 SQLAlchemy ORM 트랜잭션(`ON DELETE CASCADE`) 6종 보고서 CRUD, `E5-small` Overview 384차원 벡터 일괄 색인(`report_embeddings`), Keyword + Semantic Hybrid Search(`found`/`not_found` 구분), 원문 기반 실제 LLM 요약·Action Router(`get_report`/`find_report`/`summarize_report`) 및 Postman Collection 통합 검증
  - [🔗 보고서 처리 Agent 프로젝트 레포지토리 (report-agent-project)](https://github.com/TaeMuJin97/report-agent-project) *(`20261120` 폴더는 스켈레톤 코드 보관, 전체 구현은 별도 레포)*
- **[Day 26 (2026-11-23)](./20261123/)**: Basic RAG & LangChain 서비스 파이프라인 구축
  - **주요 학습 내용**: Retrieval–Augment–Generation 5단계 흐름 및 기존 E5·`pgvector` 검색 어댑터(`make_retriever`) 연동, `Document`(`page_content`/`metadata`) 변환과 `candidate_k`·`context_k`·글자 예산 기반 Context 구성(`included_ids` 분리 보관), `ChatPromptTemplate`·`ChatOpenAI`·`RunnableLambda`·LCEL(`|`) 조립과 `invoke()` 실행 시점 분리, Pydantic Structured Output 기반 출처 ID 검증(`Citation Validity`)·Grounding 대조 및 FastAPI 엔드포인트 통합
- **[Day 27 (2026-11-24)](./20261124/)**: LangChain RAG & Reranking 고도화 (`Query Rewrite · Multi-query · Cross-Encoder`)
  - **주요 학습 내용**: 실패 위치별 진단 체계, 대화 History 기반 Query Rewrite(`needs_clarification` 조기 중단 및 원 질문 보존), Multi-query 질의 확장과 `chunk_id` 기준 중복 제거 병합, RTX 5080 CUDA GPU Cross-Encoder(`BAAI/bge-reranker-v2-m3`) 재정렬, 7단계 LCEL 파이프라인 통합(`trace`·`timing_ms` 관측성 및 `StageError` 격리), 동일 조건 Before/After 비교 및 CUDA 동기화 Latency 실측(Cold Start `4,683ms` → Warm-up `36.24ms`), FastAPI `/api/v1/rag/answer` 연동(`trusted_role` 서버 고정·`200`/`422`/`502` 상태 코드 분리)
  - [📄 Day 27 실습 종합 보고서 (DAY27_SUMMARY.md)](./20261124/mentee/DAY27_SUMMARY.md)
- **[Day 28 (2026-11-25)](./20261125/)**: RAG Evaluation & Debugging 및 Agent Tool Quality Gate 구축
  - **주요 학습 내용**: System→Retrieval→Rerank/Context→Generation 순차 실패 위치 분류, Gold Dataset 계약 검증(복수 정답·No-answer `[]`·Gold Leakage 차단), `Recall@k`·`Precision@k`·`Hit@k` 및 `RR`·`MRR`·`nDCG` 지표 구현, Claim-level `Faithfulness`·`Relevance`·`Correctness` 구분, LangChain `Runnable` 기반 Evaluation Runner(`safe_target_input`·`invoke_target`), 오프라인 Paired A/B 비교(`baseline` vs `rerank_only`) 및 `--live` 실측 디버깅(`gpt-4o-mini` 호환성 해결·`rewrite` `clarification_required` 과민 판정 교차 검증), Agent Tool 연결 전 1차 Quality Gate(`precheck_passed`) 집계
  - [📄 Day 28 실습 종합 보고서 (DAY28_SUMMARY.md)](./20261125/mentee/DAY28_SUMMARY.md)

</details>

<details>
<summary><b>Part 4. AI Agent & 서비스 통합 (Day 29 ~ 33)</b> — Tool Calling · 5-Tool 제어 · CRUD/인덱싱 · Frontend 통합</summary>

- **[Day 29 (2026-11-26)](./20261126/)**: AI Agent Fundamentals & Tool Calling (`@tool` · `ToolMessage` · `create_agent`)
  - **주요 학습 내용**: 기존 `report_agent_lab` DB 읽기 전용 재사용(`reports`·`report_embeddings`·`report_read_view`), AI Agent·RAG·Workflow 실행 구조 비교, `Tool Call`↔`ToolMessage` 순환 흐름과 `@tool`·Pydantic 스키마 설계, CUDA `E5`·`pgvector`·GPU `Cross-Encoder` 기반 RAG Tool 및 보고서 인덱싱 상태 조회 Read-only Tool(`lookup_status`) 구현, `create_agent` 2개 Tool 통합, 오류·권한(`ALLOWED_CATEGORIES`)·호출 제한 정책 및 미검증 `RPT-번호` 인용 시 `502` 차단, FastAPI `/api/agent/ask` 연동 및 오프라인 `pytest` 단위 계약 검증
- **[Day 30 (2026-11-27)](./20261127/)**: LangChain 기술보고서 Agent 개인 일일 프로젝트 (`SRS` · `RAG` · `Agent`)
  - **주요 학습 내용**: `Day30_SRS_v1.0` 요구사항명세서 기반 기존 `report_agent_lab` 읽기 전용 재사용, CUDA `E5`·`Cross-Encoder`·`pgvector` RAG와 Tool Calling 지원 LLM 기반 `create_agent` 통합, Provider-native Structured Output 및 RAG 역할별 완료 판단 적용, 단계별 `pytest`·`scripts.preflight`(DB/CUDA 점검)·`scripts.verify_live`(`--allow-paid-llm` 유료 호출 동의 분리) 및 Postman Collection(`acceptance_checklist.csv`) 통합 검증
  - [🔗 LangChain 기술보고서 Agent 프로젝트 레포지토리 (langchain-report-assistant)](https://github.com/TaeMuJin97/langchain-report-assistant) *(`20261127` 폴더는 스켈레톤 코드 보관, 전체 구현은 별도 레포)*
- **[Day 31 (2026-11-30)](./20261130/)**: FastAPI & LangChain Integration (`Runtime` · `Direct RAG` · `Agent`)
  - **주요 학습 내용**: 기존 RAG 파이프라인(`E5` 임베딩·`pgvector` 검색·`Cross-Encoder` 리랭킹·조건부 LLM 생성)을 프로세스 공유 싱글톤 `Runtime`으로 통합, 요청별 격리 컨텍스트(`request_id`·`Meter`) 분리, 고정 파이프라인 Direct RAG(`POST /api/v1/rag/ask`, 근거 0건 시 LLM 미호출)와 2-Tool Agent(`POST /api/v1/agent/ask`, `rag_search`·`lookup_status`)의 공통 `RagService`·Read-only `Repository` 재사용 구조 구현, `GET /health` 사전 준비 상태 검사(DB·CUDA·설정) 및 Fixture/Live 분리 검증
- **[Day 32 (2026-12-01)](./20261201/)**: 5-Tool 제어형 AI Agent · Sequential Calling · 서버 주도 검증 (`5 Tools` · `RequestScope` · `Execution Ledger`)
  - **주요 학습 내용**: Read-only SQL Tool 3종(`search_by_title`·`get_report_detail`·`count_reports_by_category`) 및 Pydantic 엄격 입력 스키마(`tool_inputs.py`) 확장, 단일 Agent 5개 Tool 등록 및 `TaskSpec`·`RequestScope` 기반 서버 측 허용 범위 강제, 병렬 독립 호출(`rag_search`+`lookup_status`)과 순차 의존 호출(`search_by_title`→`get_report_detail`, 선행 첫 ID 고정·`tool_trace` 순서 검증) 구현, LangChain Middleware(`ToolCallLimitMiddleware`·`ModelCallLimitMiddleware`·`@wrap_model_call`) 및 중첩 RAG LLM 호출까지 합산 통제하는 `Meter` 예산 제어, `AIMessage`·`ToolMessage`·`Execution Ledger` 3자 대조 및 `validator.py` 엄격 인용 계약 검증, `gpt-6-luna` Responses API 텍스트 블록 정규화 및 SQL 전용 요청 인용 프롬프트 트러블슈팅, 전체 오프라인 `117 passed` 및 `live_http passed`·DB 불변성 검증 완료
- **[Day 33 (2026-12-02)](./20261202/)**: Report Management(CRUD · E5 Indexing) & Same-Origin Frontend 통합 (`CRUD` · `Indexing` · `Vanilla JS`)
  - **주요 학습 내용**: 기존 Read-only AI 경로와 쓰기 전용 `ReportService`/`ReportRepository` 분리, `GET /api/v1/reports/schema-check` 사전 DDL·CASCADE·384차원 검증 및 `WriteScope`(`[D33-...]` 접두사) 기반 기존 원본 데이터 보호, `Database.write()` 단일 트랜잭션과 `FOR UPDATE`·`revision` 낙관적 동시성 제어(`409 Conflict` 방어), `content`(원문) vs `overview`(검색용 개요) 분리 및 `multilingual-e5-small` `passage:` prefix 명시적 인덱싱(GPU 연산 중 DB 락 비점유·`FRESH` 6가지 조건·수정 시 `pending`/재인덱싱), User Scenario·IA·Wireframe·API Mapping 설계(`reports/review.md`) 및 AI-assisted 구현 계획(`prompts/requirements.md`), FastAPI Same-Origin 정적 서빙 기반 Vanilla JS 연동(`requestJSON` 3단계 오류 경계·`collectDraft`·`askEndpoint`), 신규 보고서 등록~인덱싱~Direct RAG/T07~수정(stale)~재인덱싱~삭제 E2E 통합 및 전체 회귀 검증(`231 passed`, `live_http_regression passed`, 범위 외 DB 스냅샷 일치) 완료

</details>

<details open>
<summary><b>[2학기] Part 5. 데이터 엔지니어링 & AI 인프라 (Day 01 ~ 05)</b> — 통계·데이터 수집 · 정형/비정형 전처리 · ETL · Agent 배포</summary>

- **[Day 01 (2026-12-18)](./20261218/)**: 통계 분석 및 실제 데이터 수집 (`Statistics` · `Open API` · `Web Scraping` · `Manifest`)
  - **주요 학습 내용**: 검색 API 응답 시간 기술통계(`mean`/`median`/`stdev`, 변수 통제·정밀도 보존), 원천 데이터 탐색(`Iris`·`GeoJSON`·`PNG`·`Dry Bean` 13,611행), 공개 API 수집(USGS GeoJSON·Open-Meteo, `HTTP 200` 외 상태/스키마/건수 검증·`open("xb")` 원천 보존), `BeautifulSoup` 정적 HTML 스크래핑 및 `robots.txt`/이용조건 검토, `Config → Collector → Raw Storage → Validation → Manifest` 수집 파이프라인(`live`/`snapshot`/`offline`/`reuse`) 구현 및 검증
- **[Day 02 (2026-12-21)](./20261221/)**: 정형 데이터 전처리 및 품질 검증 (`Data Profiling` · `Quality Gate` · `Feature Engineering` · `Pipeline`)
  - **주요 학습 내용**: Data Profiling(`shape`·`info`·`describe`·분포 탐색) 및 `Schema` vs `dtype` 분리 검증(`to_numeric(errors="coerce")`·`np.isfinite`), 데이터 품질 6대 지표 및 결측(MCAR/MAR/MNAR·Quarantine 격리)·중복(`subset` 지정·`Dry Bean` 136행 후보 보존), IQR/Z-score 이상치 후보 탐색과 도메인 오류 구분, `concat` vs `merge`(`validate="many_to_one"`, `indicator=True`)·`json_normalize` 평탄화·`groupby` 집계, 행 단위 파생 변수(`petal_area_proxy`·`petal_ratio`) 및 Data Leakage 방지(`Split → Train fit → transform`), Quality Gate(`Pass`/`Review required`/`Failed`) 및 정형 처리 파이프라인 통합 구현

</details>