# Run the Flask server (Windows PowerShell helper)
# Creates/activates a venv, installs requirements if needed, then runs the server.

if (-not (Test-Path -Path '.venv')) {
    python -m venv .venv
}

Write-Host "Activating virtualenv..."
. .\.venv\Scripts\Activate.ps1

Write-Host "Installing requirements..."
pip install -r requirements.txt

Write-Host "Starting Flask server..."
python server\app.py
