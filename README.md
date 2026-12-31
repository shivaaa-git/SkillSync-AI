# SkillSync-AI

Resume analyzer, job-description gap checker, and tailored CV/cover-letter exporter using a React 19 frontend and a FastAPI backend backed by NVIDIA NIM (`google/gemma-2-2b-it`).

## Endpoints & Workflow

The backend (`backend/main.py`) extracts text from uploaded PDFs via `PyPDF2`, truncates inputs to stay within the small context budget of `gemma-2-2b-it`, and retries up to 3 times with fence/preamble stripping (`backend/utils/ai_helper.py`):

- `POST /api/analyze` — validates against `ScreeningResult` (`backend/schemas.py`) for score, breakdown, skills gaps, and preparation notes. If the model returns malformed JSON three times, returns a structured default fallback object (`score: 65`) with a retry notice.
- `POST /api/tailor` — returns a tailored Markdown resume.
- `POST /api/cover-letter` — returns a tailored cover letter.
- `POST /api/premium` — generates both tailored resume and cover letter in one pass.

The frontend (`frontend/`) supports editing the generated Markdown side by side and exporting to PDF or DOCX (`frontend/src/utils/pdfExport.ts`).

## Running Locally

```bash
git clone https://github.com/shivaaa-git/SkillSync-AI.git
cd SkillSync-AI

# Backend (Python 3.10+)
cd backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set NVIDIA_API_KEY
uvicorn main:app --reload --port 8000
```

In a second terminal:

```bash
cd SkillSync-AI/frontend
npm install
# optional: set VITE_API_URL=http://localhost:8000 in .env
npm run dev
```

Or run `./host_locally.sh` to start both dev servers together. Built with [Adi](https://github.com/Adiiii-i). Deployment manifests are in [`backend/render.yaml`](backend/render.yaml) and [`frontend/vercel.json`](frontend/vercel.json).

## License

MIT License. See [LICENSE](LICENSE).
