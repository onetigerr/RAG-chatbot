from __future__ import annotations

from support_rag.api.schema import AnswerRequest, AnswerResponse, Citation

from .knowledge import ARTICLES


FALLBACK_TEXT = (
    "I couldn't find information about this in our knowledge base. I will forward your request."
)


def answer_question(req: AnswerRequest) -> AnswerResponse:
    normalized_question = req.text.lower()

    for article in ARTICLES:
        if article.keyword in normalized_question:
            return AnswerResponse(
                answer=article.answer_text(),
                confidence=article.confidence,
                citations=[Citation(title=article.title, url=article.url)],
                fallback=False,
            )

    return AnswerResponse(
        answer=FALLBACK_TEXT,
        confidence=0.2,
        citations=[],
        fallback=True,
    )

