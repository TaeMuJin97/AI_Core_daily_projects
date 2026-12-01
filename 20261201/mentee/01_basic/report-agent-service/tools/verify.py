"""Day32 단계별 검증. 서버의 필수 안전 정책과 별도로 결과를 검사한다."""
from tools.todo import todo as __todo__
from app.schemas.agent import AskResponse, RagResult, ModelAnswer
from app.services.validator import citation_ids
from tools.common import require

def sequential(out):
    # [검증 목적] Sequential Calling(제목 검색 -> 첫 번째 보고서 상세 조회)의 데이터 의존성과 실행 순서를 대조한다.
    # 모델이 임의의 report_id를 추측하거나, 검색 결과가 확정되기 전에 같은 batch에서 상세 조회를 병렬 요청한 경우를 차단한다.
    titles = [x for x in out.tool_results if x.tool == 'search_by_title' and x.data.status == 'found']
    details = [x for x in out.tool_results if x.tool == 'get_report_detail' and x.data.status == 'found']
    require(bool(titles) and bool(details), 'missing_dependency')

    # 선행 제목 검색(report_id 오름차순 정렬)의 첫 번째 보고서 ID를 기준 타깃으로 확정한다.
    first_id = titles[0].data.rows[0].report_id
    # 반복 검색이 발생했더라도 첫 번째 타깃 ID가 중간에 바뀌지 않았는지 일관성을 확인한다.
    require(all(x.data.rows[0].report_id == first_id for x in titles), 'changed_target')

    # 후속 get_report_detail 호출들이 모두 선행 검색에서 확정된 first_id를 조회했는지 검증한다.
    require(all(x.data.report_id == first_id for x in details), 'wrong_detail_id')

    # tool_trace 위치(인덱스)를 비교해 선행 검색 완료 이후에 후속 상세 조회가 기록되었는지 순서를 확인한다.
    positions = {t.tool_call_id: i for i, t in enumerate(out.tool_trace)}
    require(positions[titles[0].tool_call_id] < min(positions[d.tool_call_id] for d in details), 'trace_order')
    return first_id

def execution_budget(meter, settings):
    # [검증 목적] 요청 단위로 격리된 Meter의 호출 예약 수치가 서버 설정 상한(Settings) 이내인지 검증한다.
    # Agent 판단 루프의 모델 호출뿐 아니라 rag_search 내부의 중첩 RAG 생성 LLM 호출까지
    # 동일 Meter에서 합산 예약(meter.reserve)되므로, 전체 호출 예산 계약을 이 경계에서 통합 확인한다.
    summary = meter.summary()

    # Tool 함수 본문 진입 기준 예약 횟수가 설정된 최대 Tool 호출 상한(기본 max_tool_calls=4) 이내인지 검사한다.
    require(summary['tool_calls'] <= settings.max_tool_calls, 'tool_budget')

    # Agent 판단 + RAG 내부 생성을 합산한 총 Model 호출 예약 횟수가 상한(기본 max_model_calls=14) 이내인지 검사한다.
    require(summary['model_calls'] <= settings.max_model_calls, 'model_budget')

    # 토큰 사용량(usage_metadata)이 관측된 호출 수가 전체 모델 호출 예약 수를 초과할 수 없음을 확인한다.
    require(summary['usage_observed_calls'] <= summary['model_calls'], 'usage_contract')
    require(summary['latency_ms'] >= 0, 'latency_contract')
    return summary

def verify_answer(raw, required, rid=None):
    out = AskResponse.model_validate(raw)
    # TODO D32-B08-01: HTTP 200과 별도로 업무 완료 상태를 검사하세요.
    require(__todo__("UNIMPLEMENTED_D32-B08-01"), 'not_completed')
    found = {x.tool for x in out.tool_trace if x.status == 'found'}
    # TODO D32-B08-02: 필요한 Tool 실행을 검사하세요.
    require(__todo__("UNIMPLEMENTED_D32-B08-02"), 'required_tools')
    require({x.tool for x in out.tool_trace} <= required, 'unexpected_tool')
    ids = [x.source_id for x in out.sources]
    require(citation_ids(ModelAnswer(status=out.status, answer=out.answer, source_ids=ids), set(ids)), 'citation')
    require(all(x.source_id == f'RPT-{x.report_id}' for x in out.sources), 'source_identity')
    if 'rag_search' in required:
        require({x.report_id for x in out.sources} == {rid}, 'source_id')
    else:
        require(not out.sources, 'sql_sources')
    calls = {x.tool_call_id:(x.tool,x.status) for x in out.tool_trace}
    require(len(calls)==len(out.tool_trace), 'duplicate_trace')
    require({x.tool_call_id for x in out.tool_results} == {t.tool_call_id for t in out.tool_trace if t.tool != 'rag_search'}, 'sql_trace_coverage')
    require(out.validation.citations_match_context, 'citation_flag')
    require(len({x.tool_call_id for x in out.tool_results}) == len(out.tool_results), 'duplicate_sql_result')
    for item in out.tool_results:
        require(calls.get(item.tool_call_id)==(item.tool,item.data.status), 'sql_trace')
    if required == {'search_by_title','get_report_detail'}:
        sequential(out)
    return out
