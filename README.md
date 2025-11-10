# ProblemIncident - FastAPI + PostgreSQL в Docker

Простое приложение для управления инцидентами на FastAPI.

## Функционал
- Создание инцидента
- Список всех инцидентов
- Обновление статуса инцидента
- Swagger UI по адресу `/docs`

## Технологии
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Alembic](https://alembic.sqlalchemy.org/)
- [PostgreSQL](https://www.postgresql.org/)

## Запуск проекта

1. Клонируйте репозиторий:

```bash
git clone https://github.com/Tqgeng/problem_incident.git
cd problem_incident
```

2. Соберите и запустите контейнеры:
```bash
docker compose up -d
```
3. Приложение будет доступно по адресу:

Swagger UI: http://localhost:8000/docs

4. Как получить токен
- Регистрация POST /api/v1/auth/register
- Авторизация POST /api/v1/auth/login (username (mail), password) - использовать access-token в Authorization: Bearer <token>. (либо использовать OAuth2)

5. Основные ручки

- POST /api/v1/incidents - создать инцидент.
- GET /api/v1/incidents?status=<status>&limit=<n>&offset=<n> - список с фильтром по статусу.
- PATCH /api/v1/incidents/{incident_id} - обновить статус инцидента по id.

Все требуют авторизацию Bearer <token>.
