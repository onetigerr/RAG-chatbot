from fastapi import APIRouter, FastAPI
from fastapi.responses import HTMLResponse

from support_rag.api.schema import AnswerRequest, AnswerResponse
from support_rag.core.responder import answer_question


app = FastAPI(title="Customer Support RAG API", version="0.1.0")
router = APIRouter(prefix="/api/v1")


@router.get("/healthz")
def healthz():
    return {"status": "ok"}


@router.post("/answer", response_model=AnswerResponse)
def answer(req: AnswerRequest) -> AnswerResponse:
    return answer_question(req)


HTML_PAGE = """
<!DOCTYPE html>
<html lang=\"en\">
<head>
    <meta charset=\"UTF-8\" />
    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
    <title>Customer Support RAG</title>
    <style>
        :root { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; color: #111; background: #f6f7f9; }
        body { margin: 0; padding: 2rem; display: flex; justify-content: center; }
        .card { background: #fff; padding: 2rem; border-radius: 16px; box-shadow: 0 15px 35px rgba(0,0,0,0.08); width: min(640px, 100%); }
        h1 { margin-top: 0; }
        label { display: block; margin-bottom: 0.5rem; font-weight: 600; }
        textarea { width: 100%; min-height: 120px; padding: 0.75rem; border-radius: 12px; border: 1px solid #cfd4dc; font-size: 1rem; resize: vertical; }
        button { margin-top: 1rem; padding: 0.75rem 1.5rem; border: none; border-radius: 999px; background: #111; color: #fff; font-size: 1rem; cursor: pointer; }
        button:disabled { opacity: 0.6; cursor: not-allowed; }
        .result { margin-top: 1.5rem; padding: 1rem; border-radius: 12px; background: #f2f4f7; min-height: 80px; }
        .meta { font-size: 0.9rem; color: #555; margin-top: 0.75rem; }
        .citation { font-size: 0.9rem; margin-top: 0.25rem; }
        .error { color: #c00; font-weight: 600; }
    </style>
</head>
<body>
    <div class=\"card\">
        <h1>Customer Support RAG</h1>
        <p>Enter a question and press “Get answer”. The form calls <code>/api/v1/answer</code>.</p>
        <form id=\"qa-form\">
            <label for=\"question\">Your question</label>
            <textarea id=\"question\" placeholder=\"For example: Do you ship internationally?\" required></textarea>
            <button type=\"submit\">Get answer</button>
        </form>
        <div id=\"result\" class=\"result\">Answer will appear here.</div>
        <div id=\"meta\" class=\"meta\"></div>
        <div id=\"citations\"></div>
    </div>
<script>
const form = document.getElementById('qa-form');
const questionEl = document.getElementById('question');
const resultEl = document.getElementById('result');
const metaEl = document.getElementById('meta');
const citationsEl = document.getElementById('citations');

form.addEventListener('submit', async (event) => {
    event.preventDefault();
    const text = questionEl.value.trim();
    if (!text) return;
    form.querySelector('button').disabled = true;
    resultEl.textContent = 'Requesting answer…';
    metaEl.textContent = '';
    citationsEl.innerHTML = '';

    try {
        const response = await fetch('/api/v1/answer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });

        if (!response.ok) {
            throw new Error(`API error: ${response.status}`);
        }

        const data = await response.json();
        resultEl.textContent = data.answer;
        metaEl.textContent = `confidence=${data.confidence.toFixed(2)} · fallback=${data.fallback}`;

        if (data.citations && data.citations.length > 0) {
            citationsEl.innerHTML = '<strong>Sources:</strong>' + data.citations.map((c) => `\n                <div class=\"citation\">• <a href=\"${c.url}\" target=\"_blank\">${c.title}</a></div>`).join('');
        }
    } catch (err) {
        resultEl.innerHTML = `<span class=\"error\">${err.message}</span>`;
    } finally {
        form.querySelector('button').disabled = false;
    }
});
</script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
def landing_page() -> HTMLResponse:
    return HTMLResponse(content=HTML_PAGE)


app.include_router(router)
