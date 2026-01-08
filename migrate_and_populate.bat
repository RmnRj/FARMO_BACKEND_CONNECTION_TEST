@echo off
echo ========================================
echo Farmo Backend - Migrate and Create Demo Users
echo ========================================
echo.

cd /d "d:\BE\Final Project\Farmo\Code\Farmo-Backend"

echo Step 1: Running migrations...
.venv_farmo\Scripts\python.exe manage.py migrate

echo.
echo Step 2: Creating demo users...
.venv_farmo\Scripts\python.exe "d:\BE\Final Project\Farmo\Code-Test\Farmo_Backend_Connection_test\populate_demo_data.py"

echo.
echo ========================================
echo Done! Check demo_users.txt for credentials
echo ========================================
pause
