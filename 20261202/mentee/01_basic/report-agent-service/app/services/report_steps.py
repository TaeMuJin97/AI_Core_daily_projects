"""D33 핵심 구현. 멘토는 해설, 멘티는 난이도에 맞춘 TODO를 작성한다."""
import hashlib


def common_values(draft):
    # [D33-B01] Pydantic(ReportDraft) 계약을 통과해 공백 제거·길이 검증이 끝난 공통 필드를
    # SQL bind parameter용 딕셔너리로 매핑한다. (SQL 문자열 직접 조립 방지를 위해 값만 분리 전달)
    return {
        'title': draft.title,
        'author': draft.author,
        'content': draft.content,
        'overview': draft.overview,
    }


def next_revision(revision):
    # [D33-B02] 보고서 수정(PUT)이 성공할 때마다 낙관적 동시성 제어(Optimistic Locking) 기준이 되는
    # revision 번호를 1 증가시킨다. 이전 revision으로 들어온 오래된 수정 요청은 409 Conflict로 거절된다.
    return revision + 1


def passage_text(overview):
    # [D33-B03] multilingual-e5-small 모델의 비대칭 검색 규약에 따라
    # 검색 질문은 'query: ', DB에 저장할 문서 개요(overview)는 'passage: ' prefix를 붙여 동일 벡터 공간에 매핑한다.
    return 'passage: ' + overview


def page_offset(page, page_size):
    # D33-A01: 1부터 시작하는 페이지 번호를 SQL OFFSET으로 변환한다.
    return (page - 1) * page_size


def overview_digest(overview):
    # D33-A02: 기존 FRESH의 PostgreSQL sha256(convert_to(...,'UTF8'))와 동일하다.
    return hashlib.sha256(overview.encode('utf-8')).hexdigest()


def vector_literal(vector):
    # D33-A03: 값은 bind parameter로 전달한다. SQL 문자열에 직접 붙이지 않는다.
    return '[' + ','.join(str(float(x)) for x in vector) + ']'


def same_document(before, after):
    # D33-H01: GPU 연산 중 다른 요청이 문서를 변경했는지 검증한다.
    return before['revision'] == after['revision'] and before['overview'] == after['overview']


def next_prompt_version(active_version, changed):
    # D33-H02: 기존 Prompt 원문을 덮어쓰지 않고 변경된 경우에만 새 버전을 만든다.
    return active_version + 1 if changed else active_version
