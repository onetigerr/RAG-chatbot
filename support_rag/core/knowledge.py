from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
KB_DIR = PROJECT_ROOT / "data" / "notion_raw"


@dataclass(frozen=True)
class KnowledgeArticle:
    keyword: str
    title: str
    url: str
    confidence: float
    file_name: str

    @property
    def file_path(self) -> Path:
        return KB_DIR / self.file_name

    def answer_text(self) -> str:
        try:
            content = self.file_path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return f"Knowledge source '{self.title}' is currently unavailable."

        for line in content.splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                return stripped

        return f"Refer to {self.title} for more details."


ARTICLES = (
    KnowledgeArticle(
        keyword="return",
        title="Returns & Exchanges",
        url="https://www.notion.so/.../returns",
        confidence=0.8,
        file_name="returns.md",
    ),
    KnowledgeArticle(
        keyword="ship",
        title="Shipping Policy",
        url="https://www.notion.so/.../shipping",
        confidence=0.75,
        file_name="shipping.md",
    ),
)

