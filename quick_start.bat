@echo off
echo ========================================
echo Farmo Backend - Quick Start
echo ========================================
echo.

echo This script will:
echo 1. Create database tables
echo 2. Create 3 demo users (SuperAdmin, Farmer, Consumer)
echo 3. Save credentials to demo_users.txt
echo.

set /p confirm="Continue? (Y/N): "
if /i not "%confirm%"=="Y" (
    echo Setup cancelled.
    pause
    exit /b
)

echo.
echo Activating virtual environment...
call .venv_farmo\Scripts\activate.bat

echo.
echo Step 1: Creating migrations...
python manage.py makemigrations backend

echo.
echo Step 2: Applying migrations...
python manage.py migrate

echo.
echo Step 3: Creating demo users...
python populate_demo_data.py

echo.
echo ========================================
echo ✅ Setup Complete!
echo ========================================
echo.
echo Demo users have been created:
echo - SuperAdmin (SUPER001 / SuperAdmin@123)
echo - Farmer (FARM001 / Farmer@123)
echo - Consumer (CONS001 / Consumer@123)
echo.
echo Full details saved in: demo_users.txt
echo.
echo To start the server, run:
echo   python manage.py runserver
echo.
pause
