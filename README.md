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
![...](...)
![Главная страница](docs/projects.png)
![...](...)
![Карточка задачи с описанием](docs/task_detail.png)

## Инструкция по локальному запуску (пошагово):

1. git clone https://github.com/Singer-Tireless/taskflow
2. Создание и активация venv
3. pip install -r requirements.txt
4. Копирование .env.example в .env и настройка PostgreSQL
5. python manage.py migrate, createsuperuser, runserver.
