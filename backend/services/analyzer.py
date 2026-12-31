import logging
from utils.parser import extract_text_from_pdf
from utils.ai_helper import analyze_with_groq
from schemas import ScreeningResult

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def screen_resume(resume_bytes: bytes, job_description: str) -> ScreeningResult:
    """Parse PDF bytes, request structured screening JSON, and validate with Pydantic."""
    if not resume_bytes:
        raise ValueError("Resume file is empty.")

    logger.info("Extracting text from uploaded PDF...")
    resume_text = extract_text_from_pdf(resume_bytes)

    logger.info("Running NIM screening analysis...")
    ai_result = await analyze_with_groq(resume_text, job_description)

    return ScreeningResult(**ai_result)
