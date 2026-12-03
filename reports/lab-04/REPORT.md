# Лабораторная работа № 4. Параметризация и данные

Сиволапов Антон Юрьевич

Группа б1-пинф-32

Номер в журнале 20. Вариант 10.

## Цель и выполнение

Проверить форму входа, чекбокс и страницы HTTP-статусов тремя параметризованными тестами.

| Вход или действие | Ожидаемый результат |
| --- | --- |
| Правильные логин и пароль | You logged into a secure area! |
| Правильный логин, неверный пароль | Your password is invalid! |
| Неизвестный логин, правильный пароль | Your username is invalid! |
| Пустой логин, правильный пароль | Your username is invalid! |
| Правильный логин, пустой пароль | Your password is invalid! |
| Отметить checkbox 1 | checkbox 1, True |
| Снять отметку с checkbox 1 | checkbox 1, False |
| Открыть /status_codes/200 | This page returned a 200 status code. |
| Открыть /status_codes/404 | This page returned a 404 status code. |
| Открыть /status_codes/500 | This page returned a 500 status code. |

Фактические значения выводятся рядом с идентификаторами кейсов в отчёте pytest, в блоках Captured stdout. Журнал запуска содержит статусы каждого кейса.

1. Класс эквивалентности объединяет входы с одинаковой реакцией. Пустое поле — граница между отсутствием значения и непустой строкой.
2. `parametrize` создаёт независимые записи pytest. Цикл `for` внутри одного теста прекращается на первом необработанном падении.
3. Оракул задан параметрами `expected` и `label` в [test_lab04.py](../../tests/test_lab04.py).
4. Запускать коллекцию без `-x` и лимита `--maxfail`. Каждый параметр получает отдельный браузер.

**Вывод.** Именованные параметры делают проверяемые классы видимыми в отчёте.

При отдельных прогонах с пустыми полями сообщение иногда отсутствовало.
Два затронутых сценария прошли при последовательном изолированном запуске.
[Отчёт диагностического запуска](../../artifacts/login-isolation/report.html)

## Результаты прогона

Код работы — [test_lab04.py](../../tests/test_lab04.py).

<!-- generated-run-results -->

Последний завершённый прогон — run-06, Google Chrome на macOS. Прошло 10 из 10, падений 0, ошибок подготовки 0, пропусков 0.

- [HTML прогона](../../artifacts/run-06/report.html)
- [Журнал pytest](../../artifacts/run-06/pytest.log)
- [Отдельный PNG результатов](pytest.png)

| ID параметра | Фактический вывод |
| --- | --- |
| `test_checkbox_data[checked]` | checkbox 1 True |
| `test_checkbox_data[unchecked]` | checkbox 1 False |
| `test_login_data[empty-pass]` | Your password is invalid! |
| `test_login_data[empty-user]` | Your username is invalid! |
| `test_login_data[unknown-user]` | Your username is invalid! |
| `test_login_data[valid]` | You logged into a secure area! |
| `test_login_data[wrong-password]` | Your password is invalid! |
| `test_status_code[status-200]` | This page returned a 200 status code. For a definition and common list of HTTP status codes, go here |
| `test_status_code[status-404]` | This page returned a 404 status code. For a definition and common list of HTTP status codes, go here |
| `test_status_code[status-500]` | This page returned a 500 status code. For a definition and common list of HTTP status codes, go here |
