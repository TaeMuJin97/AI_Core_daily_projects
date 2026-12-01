from tools.todo import todo as __todo__
from typing import Annotated
from langchain.tools import tool
from langchain_core.tools import InjectedToolCallId
from app.schemas.agent import Category, K
from app.schemas.tools import Keyword, TitleToolInput
from app.tools.sql_common import execute_sql_tool


def make_title_search_tool(repo, scope, meter):
    @tool(args_schema=TitleToolInput)
    def search_by_title(keyword: Keyword, tool_call_id: Annotated[str, InjectedToolCallId],
                        category_code: Category | None = None, limit: K = 5) -> str:
        """사용자가 명시한 제목 포함 문자열을 검색한다. 최대 5건, report_id 오름차순. 의미 검색이나 본문 요약용이 아니다."""
        return execute_sql_tool('search_by_title', {'keyword': keyword,
            'category_code': category_code, 'limit': limit}, tool_call_id, scope, meter,
            # Pydantic 검증을 통과한 조회 상한(a['limit'])과 RequestScope가 확정한 카테고리(cat)를 전달한다.
            lambda a, cat: repo.search_by_title(a['keyword'], cat, a['limit']))
    search_by_title.handle_tool_error = True
    search_by_title.handle_validation_error = 'invalid_input'
    return search_by_title
