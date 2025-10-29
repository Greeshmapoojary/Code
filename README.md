# Flask Sample Web Page

This is a minimal Flask sample app that serves a simple web page and an API endpoint.

Quick start (PowerShell):

```powershell
# Create venv and install
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Run the server
python server\app.py
```

Then open http://localhost:5000 in your browser. The page will also fetch `/api/hello` and display the JSON message.

Tests:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```
