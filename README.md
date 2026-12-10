# QA89 · Demo Web Shop

Два теста на Python с Selenium и pytest для [Demo Web Shop](https://demowebshop.tricentis.com/).

- Регистрация нового пользователя. Проверяем сообщение «Your registration completed».
- Вход зарегистрированного пользователя. Проверяем, что после входа видна ссылка «Log out».

Каждый тест создаёт отдельного пользователя со случайным адресом и паролем. Перед проверкой входа фикстура регистрирует пользователя и выходит из его аккаунта. Тесты можно запускать в любом порядке.

## Запуск на macOS

В терминале проекта с установленными Python и Google Chrome выполните следующие команды.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -v
```
