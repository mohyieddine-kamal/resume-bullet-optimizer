import os

from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

PROMPT_TEMPLATE = (
    "You are a professional resume writer. Improve the following resume bullet point "
    "to make it more impactful. Use strong action verbs and keep every fact from the "
    "original. Never invent numbers, metrics, tools or results: keep the figures that "
    "are given, and where a figure would help but is missing, insert a placeholder "
    "such as [X%] or [N users] for the user to fill in. "
    "Return ONLY the improved bullet point, nothing else, no explanation.\n\n"
    "Bullet point: {bullet}"
)


class OptimizerError(Exception):
    """Raised when a bullet point cannot be optimized."""


def build_prompt(bullet: str) -> str:
    return PROMPT_TEMPLATE.format(bullet=bullet.strip())


def clean_response(text: str) -> str:
    cleaned = (text or "").strip()
    for marker in ("- ", "* ", "• "):
        if cleaned.startswith(marker):
            cleaned = cleaned[len(marker):].strip()
            break
    return cleaned


def optimize_bullet(bullet: str) -> str:
    if not bullet or not bullet.strip():
        raise OptimizerError("Please enter a bullet point to optimize.")

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise OptimizerError("GEMINI_API_KEY is not set. Add it to your .env file.")

    import google.generativeai as genai

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(MODEL_NAME)
    try:
        response = model.generate_content(build_prompt(bullet))
    except Exception as error:
        raise OptimizerError(f"The AI request failed: {error}") from error

    result = clean_response(getattr(response, "text", ""))
    if not result:
        raise OptimizerError("The model returned an empty response. Please try again.")
    return result
