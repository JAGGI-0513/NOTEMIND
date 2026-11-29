NOTEMIND - EXPORTED SITE
========================
Files
  index.html        Landing page (marketing site)
  app.html          The live notes app (needs the backend below)
  server.py         Backend: hides your API key and calls Claude
  requirements.txt  Python packages

Run it on your computer
  1. Install Python 3.10+
  2. pip install -r requirements.txt
  3. Set your key:   export ANTHROPIC_API_KEY=your_key_here
                     (Windows PowerShell: $env:ANTHROPIC_API_KEY="your_key_here")
  4. uvicorn server:app --reload
  5. Open http://127.0.0.1:8000

Put it online
  Deploy this folder to a host that runs Python (Render, Railway, Fly.io).
  Start command: uvicorn server:app --host 0.0.0.0 --port $PORT
  Add ANTHROPIC_API_KEY as a secret environment variable. Never put the key in the HTML.
  Then connect your domain in the host's settings.

Before real students use it
  - index.html: the waitlist form is a preview only and stores nothing. Connect it to a form service or your database.
  - The Pondicherry University B.Tech CSE 2023-24 syllabus is built in. Other universities are AI-generated guesses until you add the syllabus lookup.
  - Add student login, saved notes in a database, and tune the rate limit in server.py. Every AI note costs you API credits.
  - Change the name NoteMind if you want, and check that it is not already taken.
