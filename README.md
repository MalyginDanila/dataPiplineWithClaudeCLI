# DataOps Final Project 2 — ETL Data Pipeline

Простой ETL-конвейер на Python: извлечение → трансформация → загрузка транзакционных данных.

## Архитектура

```
data/raw_transactions.csv
        │
        ▼
   extract.py   — читает CSV в DataFrame
        │
        ▼
  transform.py  — группирует по категории, суммирует amount
        │
        ▼
    load.py     — сохраняет результат в CSV
        │
        ▼
data/processed_transactions.csv
```

Оркестрация выполняется через `main.py`. Логи пишутся в `pipeline.log` (все события) и `errors.log` (только ошибки).

## Локальный запуск

### Без Docker

```bash
pip install -r requirements.txt
python main.py
```

### С Docker Compose (полный пайплайн)

```bash
cp .env.example .env   # настрой переменные при необходимости
docker compose run pipeline
```

### С Docker Compose (пошагово)

```bash
docker compose up extract
docker compose up transform
docker compose up load
```

## Переменные окружения

Конфигурация хранится в файле `.env` (скрыт в `.gitignore`). Шаблон: `.env.example`.

| Переменная        | По умолчанию                        | Описание                        |
|-------------------|-------------------------------------|---------------------------------|
| `INPUT_FILE`      | `data/raw_transactions.csv`         | Входной файл с транзакциями     |
| `OUTPUT_FILE`     | `data/processed_transactions.csv`   | Итоговый файл после обработки   |
| `LOG_FILE`        | `pipeline.log`                      | Общий лог пайплайна             |
| `ERROR_LOG_FILE`  | `errors.log`                        | Лог ошибок                      |

## Тесты

```bash
pytest tests/ -v
```

Тесты покрывают: `extract` (чтение CSV), `transform` (агрегация по категориям), `load` (запись файла).

## CI/CD (GitHub Actions)

Пайплайн запускается автоматически при каждом пуше в `main` или открытии Pull Request.

**Стадии:**

| Стадия   | Что происходит                                              |
|----------|-------------------------------------------------------------|
| `build`  | Собирается Docker-образ `data-pipeline`                     |
| `test`   | Запускаются `pytest tests/` в чистом Python-окружении       |
| `deploy` | Запускается пайплайн в контейнере (только при пуше в `main`)|

**Что должно происходить при изменениях в коде:**
1. Пуш в `main` → GitHub Actions автоматически запускает все три стадии.
2. При провале тестов стадия `deploy` не выполняется.
3. При успехе — пайплайн исполняется в Docker, результат (`processed_transactions.csv`) сохраняется как GitHub Actions Artifact.

Конфигурация: `.github/workflows/ci.yml`.
