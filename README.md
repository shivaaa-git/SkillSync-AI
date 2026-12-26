# SkillSync-AI

Resume screening, JD keyword matching, CV tailoring, and cover letter web app built with FastAPI and React 19 (Vite).

## Features

- **ATS Resume Screening (`POST /api/analyze`):** Match breakdown across technical skills, experience, education, and domain alignment.
- **Resume Tailoring (`POST /api/tailor`):** Rewrites bullet points and summary sections to align with target job descriptions.
- **Cover Letter Generator (`POST /api/cover-letter`):** Generates role-specific cover letters from a CV and job description.
- **Combined Workflow (`POST /api/premium`):** Generates both tailored resume and cover letter in one pass.
- **Export Support:** Exports tailored resumes and cover letters to PDF or DOCX.

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | React 19, Vite, Tailwind CSS, Framer Motion, Three.js |
| **Backend** | FastAPI, Pydantic, Uvicorn, Gunicorn, PyPDF2 |
| **Inference** | NVIDIA NIM API (`google/gemma-2-2b-it` via OpenAI SDK) |
| **Deployment** | Vercel (`frontend`) + Render (`backend/render.yaml`) |

## Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/shivaaa-git/SkillSync-AI.git
cd SkillSync-AI
```

### 2. Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add NVIDIA_API_KEY in .env
uvicorn main:app --reload --port 8000
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

*(Optional: set `VITE_API_URL=http://localhost:8000` in `frontend/.env` for local backend testing, or use `./host_locally.sh`.)*

## License

MIT License. See [LICENSE](LICENSE).

## Contributors

- [Shiva Kumar](https://github.com/shivaaa-git)
- [Adi](https://github.com/Adiiii-i)
