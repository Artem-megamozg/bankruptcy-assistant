```markdown
# Bankruptcy Assistant

AI-ассистент для менеджеров колл-центра по банкротству физических лиц. Подсказывает формулировки, чек-листы и кейсы во время консультации с клиентом.

## Установка

```bash
git clone <repo-url>
cd bankruptcy-assistant
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Отредактировать `.env`, указать ключ GigaChat API.

## Запуск

```bash
python -m app.main
```

Открыть http://localhost:8000

## API

`POST /api/chat` — отправить вопрос ассистенту

Запрос:
```json
{"message": "Клиент боится потерять квартиру"}
```

Ответ:
```json
{"response": "Формулировка для клиента... Чек-лист юриста... Кейс компании..."}
```

`GET /health` — проверка работоспособности

Ответ:
```json
{"status": "ok", "service": "Bankruptcy Assistant"}
```

## Переменные окружения (.env)

```
GIGACHAT_CREDENTIALS=MDE5ZGNkZTctMDhlMS03MjE4LWFiZmUtMjRmNTBjYmVlYjQxOmJjOWQ2MGJlLTA4ZmEtNDZiMi1hOTkwLTRlNDI4NDE2NzUzNw==
GIGACHAT_SCOPE=GIGACHAT_API_PERS
GIGACHAT_VERIFY_SSL_CERTS=false
```

## Структура проекта

```
bankruptcy-assistant/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── chat.py
│   │   └── pages.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── gigachat_service.py
│   │   └── context_service.py
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── app.js
│   └── templates/
│       └── index.html
├── requirements.txt
└── .env.example
```
```