# ============================================================
# KinoVault — Project Setup Script (PowerShell)
# Run: .\setup_project.ps1
# ============================================================

Write-Host ""
Write-Host "=============================" -ForegroundColor Cyan
Write-Host "  KinoVault — Setup Script" -ForegroundColor Cyan
Write-Host "=============================" -ForegroundColor Cyan
Write-Host ""

# ── 1. Clean up junk files ──
Write-Host "[1/6] Cleaning project..." -ForegroundColor Yellow

# Delete pycache directories
Get-ChildItem -Path . -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
# Delete pytest cache
Get-ChildItem -Path . -Recurse -Directory -Filter ".pytest_cache" | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
# Delete IDE directories
Remove-Item -Recurse -Force ".vscode" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force ".idea" -ErrorAction SilentlyContinue
# Delete old venv
Remove-Item -Recurse -Force "venv" -ErrorAction SilentlyContinue
# Delete old database
Remove-Item -Force "db.sqlite3" -ErrorAction SilentlyContinue
# Delete Docker/test configs
Remove-Item -Force "Dockerfile" -ErrorAction SilentlyContinue
Remove-Item -Force "docker-compose.yml" -ErrorAction SilentlyContinue
Remove-Item -Force "Makefile" -ErrorAction SilentlyContinue
Remove-Item -Force "conftest.py" -ErrorAction SilentlyContinue
Remove-Item -Force "pytest.ini" -ErrorAction SilentlyContinue
# Delete unused apps
Remove-Item -Recurse -Force "apps/books" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force "apps/cinema" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force "apps/bookings" -ErrorAction SilentlyContinue

# Delete migration files (keep __init__.py)
Get-ChildItem -Path ".\apps" -Recurse -Directory -Filter "migrations" | ForEach-Object {
    Get-ChildItem -Path $_.FullName -File | Where-Object { $_.Name -ne "__init__.py" } | Remove-Item -Force -ErrorAction SilentlyContinue
}

Write-Host "  Done! Junk files removed." -ForegroundColor Green

# ── 2. Create virtual environment ──
Write-Host "[2/6] Creating virtual environment..." -ForegroundColor Yellow
py -3.12 -m venv venv
if (-Not (Test-Path ".\venv\Scripts\Activate.ps1")) {
    Write-Host "  ERROR: Failed to create venv. Is Python 3.12 installed?" -ForegroundColor Red
    exit 1
}
Write-Host "  Done!" -ForegroundColor Green

# ── 3. Activate venv ──
Write-Host "[3/6] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "  Done!" -ForegroundColor Green

# ── 4. Install dependencies ──
Write-Host "[4/6] Installing dependencies..." -ForegroundColor Yellow
pip install --upgrade pip | Out-Null
pip install -r requirements.txt
Write-Host "  Done!" -ForegroundColor Green

# ── 5. Run migrations ──
Write-Host "[5/6] Running migrations..." -ForegroundColor Yellow
python manage.py makemigrations
python manage.py migrate
Write-Host "  Done!" -ForegroundColor Green

# ── 6. Ready ──
Write-Host ""
Write-Host "=============================" -ForegroundColor Green
Write-Host "  Project is ready!" -ForegroundColor Green
Write-Host "=============================" -ForegroundColor Green
Write-Host ""
Write-Host "  Start the server:" -ForegroundColor Cyan
Write-Host "    python manage.py runserver" -ForegroundColor White
Write-Host ""
Write-Host "  Pages:" -ForegroundColor Cyan
Write-Host "    Home:     http://127.0.0.1:8000/" -ForegroundColor White
Write-Host "    Movies:   http://127.0.0.1:8000/movies/" -ForegroundColor White
Write-Host "    Login:    http://127.0.0.1:8000/auth/login/" -ForegroundColor White
Write-Host "    Register: http://127.0.0.1:8000/auth/register/" -ForegroundColor White
Write-Host "    Admin:    http://127.0.0.1:8000/admin/" -ForegroundColor White
Write-Host ""
