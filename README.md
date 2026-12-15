# По пути

Учебный проект на Django 5.2. Для запуска нужен Python 3.13 с pip. Скачайте проект через Code → Download ZIP, распакуйте и откройте терминал в папке с manage.py.

## Windows (PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

## Linux и macOS

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте http://127.0.0.1:8000/ в браузере. Для остановки нажмите Ctrl+C. Настройки DEBUG и SECRET_KEY предназначены только для локального запуска. База SQLite создаётся при миграции.

## Страницы

Главная — /, о блоге — /about/, пример записи — /posts/river/. Тексты хранятся в blog/views.py, шаблоны наследуют blog/base.html. Стили и иллюстрации находятся в blog/static/blog/.
