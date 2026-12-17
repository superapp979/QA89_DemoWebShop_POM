# QA89 · Demo Web Shop

Четыре теста на Python с Selenium и pytest для [Demo Web Shop](https://demowebshop.tricentis.com/).

- Регистрация нового пользователя. Проверяем сообщение «Your registration completed».
- Вход зарегистрированного пользователя. Проверяем, что после входа видна ссылка «Log out».
- Добавление книги Fiction. Проверяем точное название в корзине.
- Удаление книги Fiction. Проверяем отсутствие книги и сообщение о пустой корзине.

Каждый тест запускается в отдельном браузере. Перед проверкой входа фикстура регистрирует пользователя и выходит из его аккаунта. Тесты корзины работают без регистрации. Фикстура `cart_with_book` сама добавляет книгу перед удалением и проверяет её наличие.

## Запуск на macOS

В терминале проекта с установленными Python и Google Chrome выполните следующие команды.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -v
```

Отдельный запуск теста удаления

```bash
.venv/bin/python -m pytest -v tests/test_cart.py::test_remove_from_cart
```
