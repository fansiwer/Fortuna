Комади для запуску:
Віртуальне середовище та залежності
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

База даних та міграції
$env:DJANGO_SETTINGS_MODULE = "config.settings"
python manage.py makemigrations
python manage.py migrate

Створення суперкористувача (адміністратора)
python manage.py createsuperuser

Запуск сервера
python manage.py runserver
