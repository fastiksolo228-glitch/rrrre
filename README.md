# Военные самолёты — FastAPI

Простой бэкенд на FastAPI с in-memory хранением данных о военных самолётах.

Запуск (рекомендуется в виртуальном окружении):

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Эндпоинты:
- `GET /aircraft` — список самолётов
- `GET /aircraft/{id}` — получить самолёт по id
- `POST /aircraft` — создать самолёт (JSON: `name`, `country`, `role`, `year`)

Скрипты запуска для Windows:

- PowerShell: [run.ps1](run.ps1)
- CMD: [run.bat](run.bat)

