# ОКИТ. Домашнее задание 6

В проекте Python-клиент учебного банка, тесты pytest и последовательная проверка в GitHub Actions. [Аналитическая часть отчёта](REPORT.md).

## Запуск тестов

Нужны Python 3.12 и Java 17. Системные тесты запускают учебный сервер из `server/` и останавливают его по завершении.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
python -m pytest -q
```

## Результаты CI

Откройте **Actions → Static analysis**, затем нужный запуск. В **Summary** появится отчёт по проверкам, а в **Artifacts** успешного запуска можно скачать `static-analysis-report` с Markdown-файлом внутри.
