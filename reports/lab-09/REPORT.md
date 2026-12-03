# Лабораторная работа № 9. Selene

Сиволапов Антон Юрьевич

Группа б1-пинф-32

Номер в журнале 20. Вариант 10.

## Цель и выполнение

Переписать сценарии первых трёх работ с ожиданиями Selene. Дополнительная проверка на `/large` покрывает страницу варианта.

| Selenium | Selene |
| --- | --- |
| `visit("/login")` строит абсолютный URL | `browser.open("/login")` использует base_url |
| `wait.until(EC.visibility_of_element_located(...))` | `element.should(be.visible)` |
| `expected in element.text` | `element.should(have.text(expected))` |
| `len(driver.find_elements(...)) == 3` | `browser.all(...).should(have.size(3))` |

Файл тестов № 9 занимает 39 строк. Файл № 3 — 38 строк, но покрытие различается. В сопоставимом сценарии динамического приветствия Selene объединяет ожидание видимости и проверку точного текста. Измерять только суммарные строки всех трёх исходных работ некорректно, поскольку перенесена часть сценариев.

1. `should()` повторяет проверку условия до успеха или таймаута конфигурации.
2. Фикстура `selene_config` один раз задаёт адрес, имя браузера, таймаут и размер окна. Отдельный драйвер для каждого теста исключает перенос состояния.
3. Для переключения окон, работы с нативными диалогами и сложных последовательностей ввода удобно обращаться к интерфейсу Selenium.
4. [Демонстрация](../../experiments/test_lab09_screenshot.py) намеренно задаёт неправильный заголовок. Selene сохраняет PNG в папку `selene/`, а общий хук отдельно создаёт PNG и вложение в HTML.

**Вывод.** При повторяющихся проверках состояния Selene сокращает код синхронизации.

- [Копия PNG намеренного падения](selene-failure.png)

## Результаты прогона

Код работы — [test_lab09.py](../../tests/test_lab09.py).

<!-- generated-run-results -->

Последний завершённый прогон — run-07, Google Chrome на macOS. Прошло 6 из 8, падений 2, ошибок подготовки 0, пропусков 0.

- [HTML прогона](../../artifacts/run-07/report.html)
- [Журнал pytest](../../artifacts/run-07/pytest.log)
- [Отдельный PNG результатов](pytest.png)

| Проверка | Результат |
| --- | --- |
| `test_login_messages[bad-password]` | selenium.common.exceptions.TimeoutException: Message: timeout: Timed out receiving message from renderer: 29.051 |
| `test_dynamic_greeting[1]` | selenium.common.exceptions.TimeoutException: Message: timeout: Timed out receiving message from renderer: 35.468 |

Намеренно неверный заголовок привёл к `TimeoutException`. Фактический заголовок — Login Page.

- [HTML эксперимента](../../artifacts/lab09-failure/report.html)
- [PNG из Selene](../../artifacts/lab09-failure/selene/1796322515261.png)
