@echo off
call .venv_farmo\Scripts\activate.bat
python manage.py makemigrations backend
python manage.py migrate
python populate_demo_data.py
pause
