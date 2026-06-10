# Anirudh Dimri — AI Engineer Portfolio

A full-stack portfolio website with a Python FastAPI backend and a pure HTML/CSS/JS frontend.

## Project Structure

```
anirudh-portfolio/
├── frontend/
│   ├── index.html          # Main HTML
│   ├── css/
│   │   └── style.css       # All styles
│   └── js/
│       ├── neural.js       # Animated neural-network background
│       └── main.js         # Typing effect, scroll, contact form
├── backend/
│   ├── main.py             # FastAPI app
│   ├── requirements.txt
│   └── .env.example        # Copy to .env and fill in values
├── requirements.txt        # Root-level (for Render)
├── Procfile                # For Render / Railway
└── README.md
```

---

## Run Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Set up email notifications
cp backend/.env.example backend/.env
# Edit backend/.env with your SMTP creds

# 3. Start the server
uvicorn backend.main:app --reload --port 8000

# 4. Open http://localhost:8000
```

---

## Free Hosting Options

### Option 1 — Render (Recommended, 100% Free)

1. Push this repo to GitHub
2. Go to https://render.com → New Web Service
3. Connect your GitHub repo
4. Settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
   - **Environment:** Python 3
5. Add env vars (optional, for contact form email):
   - `SMTP_USER`, `SMTP_PASS`, `NOTIFY_EMAIL`
6. Deploy → get a free `.onrender.com` URL

### Option 2 — Railway

1. Push repo to GitHub
2. Go to https://railway.app → New Project → Deploy from GitHub
3. Railway auto-detects the Procfile
4. Add env vars in the Variables tab
5. Get a free `.railway.app` URL

### Option 3 — Frontend Only (Vercel / Netlify)

If you don't need the contact-form backend, host just the `frontend/` folder:
- **Vercel:** `npx vercel` in the `frontend/` directory
- **Netlify:** Drag-and-drop the `frontend/` folder at netlify.com

---

## Contact Form Email Setup (Gmail)

1. Enable 2-Factor Authentication on your Gmail account
2. Go to Google Account → Security → App Passwords
3. Generate an app password for "Mail"
4. In `backend/.env`:
   ```
   SMTP_USER=your@gmail.com
   SMTP_PASS=your_16_char_app_password
   NOTIFY_EMAIL=anirudhdimri926@gmail.com
   ```

---

## Tech Stack

| Layer    | Tech                                    |
|----------|-----------------------------------------|
| Backend  | Python, FastAPI, Uvicorn                |
| Frontend | Vanilla HTML/CSS/JS (zero dependencies) |
| Fonts    | Space Grotesk + JetBrains Mono (Google) |
| Hosting  | Render / Railway (free tier)            |
