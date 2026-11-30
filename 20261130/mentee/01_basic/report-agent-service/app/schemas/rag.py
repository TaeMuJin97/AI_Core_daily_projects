from typing import Annotated, Literal
from pydantic import StringConstraints
from app.schemas.agent import Contract, Category, Source

# Direct RAG에서는 원 질문을 검색 질문으로 사용한다.
RagQuestion = Annotated[str, StringConstraints(
    strict=True, strip_whitespace=True, min_length=5, max_length=300
)]

class RagAskRequest(Contract):
    # BEGIN D31-B02-01
    # strict=True, strip_whitespace=True, 5~300자 제약이 걸린 RagQuestion 적용
    # (Contract의 extra='forbid'와 함께 선언 외 필드 및 공백 질문을 422로 사전 차단)
    question: RagQuestion
    # END D31-B02-01
    category_code: Category | None = None

class RagAskResponse(Contract):
    request_id: str
    status: Literal['completed', 'insufficient_evidence']
    answer: str
    sources: list[Source]
    latency_ms: float
