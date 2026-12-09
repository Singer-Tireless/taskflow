# TaskFlow — Командный трекер задач (Kanban Board)

TaskFlow — Командный трекер задач (Kanban Board) — веб-приложение для управления проектами и задачами с ролевой моделью доступа и интерактивной доской.

## Стек технологий:

Python 3, Django 5, Django REST Framework (DRF), PostgreSQL, JavaScript (Fetch API), Bootstrap 5, HTML5/CSS3.

## Ключевой функционал (списком):

- Кастомная модель пользователя (AbstractUser) и система аутентификации.

- Приватные рабочие пространства и приглашение участников по логину (update_or_create).

- Разграничение прав доступа по 3 ролям (Owner, Member, Viewer) с проверкой на уровне шаблонов и бэкенда (403 Forbidden).

- Канбан-доска с 3 статусами, поиском без учета регистра и фильтрацией через Q-объекты.

- REST API эндпоинт (`PATCH /api/tasks/<id>/status/`) + мгновенное перемещение карточек между колонками на JS (Fetch API) без перезагрузки страницы.

## Скриншоты интерфейса:

![Канбан-доска](docs/board.png)

![Главная страница](docs/projects.png)

![Карточка задачи с описанием](docs/task_detail.png)

## Инструкция по локальному запуску (пошагово):

1. Скачать код с GitHub на свой ПК:
```bash
git clone https://github.com/Singer-Tireless/taskflow
cd taskflow
```
2. Создать и активировать виртуальное окружение:
```bash
python -m venv venv

# Для Windows:
venv\Scripts\activate

# Для Linux / macOS:
source venv/bin/activate
```
3. Установить все библиотеки из requirements.txt:
```bash
pip install -r requirements.txt
```
4. Создать локальную базу данных в PostgreSQL (например, taskflow_db через pgAdmin или psql).

5. Создать файл .env на основе образца .env.example:
Скопировать .env.example -> переименовать в .env и вписать свой SECRET_KEY и пароль от локального PostgreSQL.

6. Применить готовые миграции, создать админа и запустить сервер:
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
После этого сайт открывается в браузере по адресу http://127.0.0.1:8000
