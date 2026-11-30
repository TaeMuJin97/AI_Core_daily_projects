from uuid import uuid4
import logging
from pydantic import ValidationError
from app.schemas.agent import RagResult
from app.schemas.rag import RagAskRequest, RagAskResponse
from app.services.metrics import Meter
from app.services.errors import ServiceError
from app.services.validator import check_tool_output
from app.rag.ids import explicit_ids

logger = logging.getLogger('uvicorn.error')

class RagService:
    def __init__(self, settings, pipeline):
        self.settings = settings
        self.pipeline = pipeline

    def run(self, question, query, category_code, k, meter):
        # HTTP와 분리된 업무 메서드. 내일 Tool에서도 호출할 수 있다.
        question_ids = explicit_ids(question)
        query_ids = explicit_ids(query)
        # 명시 ID를 포함한 질문을 다른 보고서 검색으로 바꿔 LLM에 넘기지 않는다.
        if question_ids and query_ids != question_ids:
            raise ServiceError('VALIDATION_ERROR', 'query_id_scope')
        requested_ids = question_ids or query_ids
        if type(k) is not int or not 1 <= k <= min(5, self.settings.retrieve_k):
            raise ServiceError('VALIDATION_ERROR')
        # BEGIN D31-B07-01
        # TODO D31-B07-01: 공통 업무 함수에서 Pipeline을 호출하고 반환값을 raw에 저장하세요.
        # HTTP 계약과 분리된 공통 RAG 업무 메서드(run)에서 RagPipeline을 호출한다.
        # 오늘 Direct RAG(ask)와 07-B/내일의 rag_search Tool이 이 메서드를 같은 프로세스에서 공유한다.
        # 반환된 raw dict는 바로 아래에서 RagResult Pydantic 스키마 및 상태·출처 규칙으로 재검증된다.
        raw = self.pipeline.run(question, query, category_code, k, meter)
        # END D31-B07-01
        try:
            result = RagResult.model_validate(raw)
        except ValidationError:
            raise ServiceError('OUTPUT_CONTRACT_ERROR', 'invalid_rag_result') from None
        if result.status not in ('found', 'not_found'):
            raise ServiceError('OUTPUT_CONTRACT_ERROR', 'rag_status_rule')
        if (result.status == 'found') != bool(result.sources):
            raise ServiceError('OUTPUT_CONTRACT_ERROR', 'rag_sources_rule')
        # 공통 Service에서도 Source ID와 실제 검색 범위의 계약을 확인한다.
        # Pipeline 내부 Citation 검사(실제 Context와 대조)를 대신하는 검사는 아니다.
        try:
            check_tool_output('rag_search', result.model_dump())
        except ServiceError:
            raise ServiceError('OUTPUT_CONTRACT_ERROR', 'rag_result_citation') from None
        if result.query != query:
            raise ServiceError('OUTPUT_CONTRACT_ERROR', 'rag_query_mismatch')
        if any((requested_ids and s.report_id not in requested_ids)
               or (category_code is not None and s.category_code != category_code)
               for s in result.sources):
            raise ServiceError('OUTPUT_CONTRACT_ERROR', 'rag_source_scope')
        return result

    def ask(self, body: RagAskRequest) -> RagAskResponse:
        # 현재 요청 전용 ID와 Meter: 다른 요청과 공유하지 않는다.
        request_id = str(uuid4())
        meter = Meter(self.settings)
        try:
            # BEGIN D31-B07-02
            # TODO D31-B07-02: 현재 요청 질문·Category와 설정된 context_k, 요청 전용 Meter로 run을 실행하세요.
            # Direct RAG에서는 원 질문(body.question)을 검색 질문(query)으로도 그대로 사용한다.
            # k 값은 클라이언트가 덮어쓰지 못하도록 서버 설정(self.settings.context_k)을 전달하고,
            # 요청마다 새로 만든 전용 meter를 넘겨 실행 시간·호출 예산을 격리 측정한다.
            result = self.run(
            body.question, body.question, body.category_code,
            self.settings.context_k, meter,
        )
            # END D31-B07-02
        except ServiceError as exc:
            logger.warning('rag request=%s error=%s metrics=%s',
                           request_id, exc.code, meter.summary())
            raise
        status = ('completed' if result.status == 'found'
                  else 'insufficient_evidence')
        metrics = meter.summary()
        # 원문, 비밀, Query가 아닌 안전한 실행 수치만 기록한다.
        logger.info('rag request=%s status=%s metrics=%s',
                    request_id, status, metrics)
        return RagAskResponse(
            request_id=request_id, status=status,
            answer=result.answer, sources=result.sources,
            latency_ms=float(metrics['latency_ms']),
        )
