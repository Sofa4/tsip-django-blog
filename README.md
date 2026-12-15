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


1. При первой установке на пустой базе SQLite команда `migrate` автоматически создаёт администратора, если включён `DEBUG`. Логин — `admin`, пароль — `admin123`. Если в базе уже есть пользователи, их учётные записи и пароли сохраняются.
2. Отправьте форму на http://127.0.0.1:8000/reviews/ и убедитесь, что текст пока скрыт.
3. Войдите в http://127.0.0.1:8000/admin/blog/review/ и откройте отзыв, нажав на ФИО. Прочитайте его, отметьте «Проверено» и сохраните.
4. Обновите страницу отзывов. Теперь видны ФИО и текст. Email остаётся в админке. Если снять отметку и сохранить, отзыв снова исчезнет.

**Только для локальной проверки.** Тестовый пароль публичный. Перед открытием доступа по сети удалите тестовую учётную запись или смените пароль. Отключение DEBUG не удаляет уже созданного пользователя.

Для запуска тестов в Windows выполните `.\.venv\Scripts\python.exe manage.py test`, в Linux и macOS с активным окружением — `python manage.py test`.
