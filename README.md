# AI Insurance Claims Processing Agent

Upload an FNOL (First Notice of Loss) PDF and extract structured claim fields using Groq LLM, then route the claim automatically.

## Setup

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your Groq API key:
   ```bash
   copy .env.example .env
   ```
4. Start the API:
   ```bash
   python -m uvicorn main:app --host 127.0.0.1 --port 8000
   ```
5. Start the UI (in another terminal):
   ```bash
   cd frontend
   streamlit run app.py
   ```

## API

- `POST /process-claim` — upload a PDF file (`file` form field)

## Routes

Claims may be routed to: Fast-track, Manual Review, Specialist Queue, or Investigation Flag.
