# My Ecommerce Project

Лабораторная работа №3: модульные тесты, coverage, GitHub Actions.

## Запуск тестов

```bash
pip install -r requirements.txt
coverage run -m pytest -v
coverage report -m --fail-under=80
