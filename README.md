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

## Книга отзывов и панель администратора

1. Остановите сервер или откройте второй терминал в папке проекта. В Windows выполните команды ниже. В Linux и macOS активируйте окружение и замените `.\.venv\Scripts\python.exe` на `python`.

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py test
```

2. Задайте логин и пароль администратора. При вводе пароля символы не отображаются. Если сервер остановлен, запустите его снова.
3. Отправьте форму на http://127.0.0.1:8000/reviews/ и убедитесь, что текст пока скрыт.
4. Войдите в http://127.0.0.1:8000/admin/blog/review/ и откройте отзыв, нажав на ФИО. Прочитайте его, отметьте «Проверено» и сохраните.
5. Обновите страницу отзывов. Теперь видны ФИО и текст. Email остаётся в админке. Если снять отметку и сохранить, отзыв снова исчезнет.

Коммиты соответствуют трём практикам. Для проверки всех функций используйте последнюю версию ветки main.
