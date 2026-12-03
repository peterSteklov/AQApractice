# Автоматизированное тестирование веб-приложений

Сиволапов Антон Юрьевич, группа б1-пинф-32. Номер в журнале 20, вариант 10.

Единый проект Python, Selenium WebDriver, pytest и Selene. Стенд по умолчанию — [The Internet](https://the-internet.herokuapp.com/).

## Установка и запуск

Нужны Python 3.10 или новее, Chrome либо Firefox и доступ к стенду. Selenium Manager подбирает совместимый драйвер при первом запуске.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest test_smoke.py -v
python -m pytest tests/test_lab01.py -v
python -m pytest tests -v --html=artifacts/report.html --self-contained-html
python -m pycodestyle conftest.py settings.py test_smoke.py pages tests experiments scripts
```

Windows PowerShell: активация `.venv\Scripts\Activate.ps1`. Можно также запускать команды через `.venv\Scripts\python.exe`.

Для трёх последовательных прогонов с раздельными артефактами используйте `python scripts/run_suite.py`. Для параллельного выполнения внутри каждого прогона добавьте `--workers 3`. Для изолированных демонстраций работ № 2 и № 9 запустите `python scripts/run_suite.py --experiments`. Демонстрации специально содержат падающие проверки. Контрольный опыт работы № 2 с двумя управляемыми задержками запускается отдельно командой `python -m pytest experiments/test_lab02_controlled.py -v`.

| Переменная | По умолчанию | Назначение |
| --- | --- | --- |
| `BASE_URL` | `https://the-internet.herokuapp.com` | Адрес стенда |
| `BROWSER` | `chrome` | `chrome` или `firefox` |
| `HEADLESS` | `1` | `0` открывает видимое окно |
| `WAIT_TIMEOUT` | `10` | Таймаут явных ожиданий и Selene, с |
| `PAGE_TIMEOUT` | `40` | Таймаут загрузки страницы, с |
| `ARTIFACTS_DIR` | `artifacts` | Журналы и вложения |
| `UPLOAD_ROOT`, `DOWNLOAD_ROOT` | Временный каталог ОС | Родительские каталоги изолированных временных папок |

Пример запуска Firefox: `BROWSER=firefox HEADLESS=0 python -m pytest tests/test_lab05.py -v`. На Windows задайте переменные командой `$env:BROWSER = "firefox"`.

## Состав проекта

- `settings.py` хранит настройки, `conftest.py` создаёт браузер, ожидания и временные каталоги, прикладывает PNG при падениях.
- `pages/` содержит Page Object для работ № 3, 9 и 10.
- `tests/` содержит по одному файлу на лабораторную.
- `experiments/` содержит отдельные намеренно нестабильные и падающие проверки.
- `reports/` содержит десять отдельных папок с отчётами.
- `artifacts/` содержит результаты pytest. `report.html` содержит статусы, длительность, сообщения об ошибках и PNG браузера для упавших проверок.

Вариант 10 задаёт окна, ползунок, загрузку файла и большую DOM-структуру. В отчётах отмечены случаи, когда для других обязательных механик понадобились дополнительные страницы того же стенда. Таблица методички называет ползунок `/sliders`. На стенде используется `/horizontal_slider`.

## Отчёты

В каждой папке находятся отчёт и отдельный PNG с результатами. Исходные результаты и общая таблица прогонов приведены в отчёте № 10.

- [Лабораторная № 01](reports/lab-01/REPORT.md)
- [Лабораторная № 02](reports/lab-02/REPORT.md)
- [Лабораторная № 03](reports/lab-03/REPORT.md)
- [Лабораторная № 04](reports/lab-04/REPORT.md)
- [Лабораторная № 05](reports/lab-05/REPORT.md)
- [Лабораторная № 06](reports/lab-06/REPORT.md)
- [Лабораторная № 07](reports/lab-07/REPORT.md)
- [Лабораторная № 08](reports/lab-08/REPORT.md)
- [Лабораторная № 09](reports/lab-09/REPORT.md)
- [Лабораторная № 10](reports/lab-10/REPORT.md)
