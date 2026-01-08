@echo off
echo ========================================
echo Farmo Backend Setup Script
echo ========================================
echo.

echo Activating virtual environment...
call .venv_farmo\Scripts\activate.bat

echo.
echo Creating migrations...
python manage.py makemigrations

echo.
echo Running migrations...
python manage.py migrate

echo.
echo Creating demo users...
python manage.py create_demo_users

echo.
echo ========================================
echo Setup completed!
echo Check demo_users.txt for login details
echo ========================================
pause
