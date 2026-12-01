"""Day31 07-B: FastAPI와 기존 LangChain Agent의 연결."""
from tools.todo import todo as __todo__
from uuid import uuid4
import logging
from fastapi import APIRouter, Request
from app.schemas.agent import AskRequest, AskResponse
from app.services.metrics import Meter
from app.services.errors import ServiceError
from app.services.task import task_report_ids

router = APIRouter(prefix='/api/v1')
logger = logging.getLogger('uvicorn.error')

@router.post('/agent/ask', response_model=AskResponse)
def ask(body: AskRequest, request: Request):
    # [1단계: 사전 입력 검증] 제목 검색어 내 리터럴과 실제 조회 대상 report_id를 구분한 뒤,
    # 유효하지 않은 ID 범위 요청은 GPU·DB·LLM 자원을 소모하기 전에 422(VALIDATION_ERROR)로 즉시 거절한다.
    task_report_ids(body.question)

    # [2단계: 공유 런타임 및 요청별 격리 컨텍스트 준비]
    # Runtime(DB 풀, Repository, GPU 임베딩/리랭커, RagService)은 프로세스 내에서 공유 재사용하고,
    # 요청 추적 ID(request_id)와 호출 예산·시간 계측기(Meter)는 HTTP 요청마다 독립 생성해 격리한다.
    runtime = request.app.state.get_runtime()
    runtime.health()
    request_id = str(uuid4())
    meter = Meter(runtime.settings)

    try:
        # [3단계: Agent 서비스 위임 실행]
        # 5개 Tool 등록, TaskSpec/RequestScope 범위 통제, Middleware 호출 제한 및 Validator 최종 계약 검증은
        # HTTP 계층과 분리된 AgentService.ask() 내부에서 수행된다.
        result = runtime.agent.ask(request_id, body, meter)
    except ServiceError as exc:
        # 실패 시에도 민감한 원문·키를 제외하고 요청 ID, 표준 에러 코드, 안전 계측 요약만 기록한다.
        logger.warning('agent request=%s error=%s metrics=%s', request_id, exc.code, meter.summary())
        raise

    # [4단계: 안전 메트릭 로깅 및 응답 계약 반환]
    # Execution Ledger 원문이나 프롬프트 대신 상태·호출 수·지연 시간 등 안전한 수치만 로그에 남기고,
    # FastAPI response_model(AskResponse) 직렬화 계약을 통과한 최종 결과를 반환한다.
    logger.info('agent request=%s status=%s metrics=%s', request_id, result['status'], meter.summary())
    return result