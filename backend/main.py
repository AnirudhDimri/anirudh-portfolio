"""
Anirudh Dimri — Portfolio Backend
FastAPI server serving static files + contact form API
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Anirudh Dimri Portfolio API", version="1.0.0")

# ── CORS ──────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Models ────────────────────────────────────────────────────────
class ContactForm(BaseModel):
    name: str
    email: EmailStr
    subject: str = "Portfolio Contact"
    message: str


# ── Contact Endpoint ──────────────────────────────────────────────
@app.post("/api/contact")
async def contact(form: ContactForm):
    """Receive contact form data and send email notification."""

    smtp_host   = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port   = int(os.getenv("SMTP_PORT", 587))
    smtp_user   = os.getenv("SMTP_USER", "")
    smtp_pass   = os.getenv("SMTP_PASS", "")
    notify_to   = os.getenv("NOTIFY_EMAIL", "anirudhdimri926@gmail.com")

    if smtp_user and smtp_pass:
        try:
            msg = MIMEMultipart("alternative")
            msg["Subject"] = f"[Portfolio] {form.subject}"
            msg["From"]    = smtp_user
            msg["To"]      = notify_to

            html_body = f"""
            <html><body style="font-family:sans-serif;max-width:600px">
              <h2 style="color:#63b3ed">New Portfolio Message</h2>
              <p><strong>From:</strong> {form.name} ({form.email})</p>
              <p><strong>Subject:</strong> {form.subject}</p>
              <hr/>
              <p style="white-space:pre-wrap">{form.message}</p>
              <hr/>
              <p style="color:#718096;font-size:12px">Sent via anirudhdimri.dev contact form</p>
            </body></html>
            """
            msg.attach(MIMEText(html_body, "html"))

            with smtplib.SMTP(smtp_host, smtp_port) as server:
                server.starttls()
                server.login(smtp_user, smtp_pass)
                server.sendmail(smtp_user, notify_to, msg.as_string())

        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Email error: {str(e)}")

    # Always log to console (useful for Render/Railway logs)
    print(f"\n📩 Contact from {form.name} <{form.email}>")
    print(f"   Subject : {form.subject}")
    print(f"   Message : {form.message[:120]}...")

    return {"status": "ok", "message": "Message received!"}


# ── Health Check ──────────────────────────────────────────────────
@app.get("/api/health")
@app.head("/api/health")
async def health():
    return {"status": "ok", "service": "Anirudh Dimri Portfolio"}


# ── Serve Frontend ────────────────────────────────────────────────
FRONTEND_DIR = Path(__file__).parent.parent / "frontend"

if FRONTEND_DIR.exists():
    app.mount("/css", StaticFiles(directory=str(FRONTEND_DIR / "css")), name="css")
    app.mount("/js",  StaticFiles(directory=str(FRONTEND_DIR / "js")),  name="js")

    @app.get("/")
    async def serve_index():
        return FileResponse(str(FRONTEND_DIR / "index.html"))

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        file_path = FRONTEND_DIR / full_path
        if file_path.exists() and file_path.is_file():
            return FileResponse(str(file_path))
        return FileResponse(str(FRONTEND_DIR / "index.html"))
