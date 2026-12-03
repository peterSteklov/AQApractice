"""Render actual JUnit test outcomes as separate Chrome screenshots."""

import argparse
from contextlib import closing
import sys
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

from selenium.webdriver.common.by import By

ROOT = Path(__file__).resolve().parents[1]


def status(case):
    for name in ("error", "failure", "skipped"):
        if case.find(name) is not None:
            return name.upper()
    return "PASSED"


def result_page(title, cases, run):
    rows = []
    for case in cases:
        outcome = status(case)
        name = escape(case.get("name", ""))
        elapsed = escape(case.get("time", ""))
        rows.append(
            f'<tr class="{outcome}"><td>{name}</td>'
            f'<td>{outcome}</td><td>{elapsed}</td></tr>'
        )
    return f"""<!doctype html>
<meta charset="utf-8">
<title>{escape(title)}</title>
<style>
body {{ font: 17px system-ui; padding: 30px; margin: 0; color: #172430 }}
main {{ width: 1280px; box-sizing: border-box; padding: 22px }}
table {{ border-collapse: collapse; width: 100% }}
td,th {{ padding: 7px 13px; border-bottom: 1px solid #cdd7df;
         text-align: left }}
th {{ background: #e5edf5 }}
.PASSED td:nth-child(2) {{ color: #09643c; font-weight: bold }}
.ERROR td:nth-child(2), .FAILURE td:nth-child(2) {{
  color: #942128; font-weight: bold }}
</style>
<main><h1>{escape(title)}</h1>
<p>Сиволапов Антон Юрьевич · б1-пинф-32 · Вариант 10</p>
<p>Результаты pytest из JUnit XML · {escape(run)} · Всего {len(cases)}</p>
<table><thead><tr><th>Проверка</th><th>Статус</th><th>Секунды</th>
</tr></thead><tbody>{''.join(rows)}</tbody></table></main>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("junit", type=Path)
    args = parser.parse_args()
    cases = list(ET.parse(args.junit).iter("testcase"))
    sys.path.insert(0, str(ROOT))
    from conftest import make_driver

    with closing(make_driver()) as driver, TemporaryDirectory() as d:
        driver.set_window_size(1400, 1400)
        file = Path(d) / "results.html"
        for number in range(1, 11):
            lab = f"lab{number:02d}"
            group = [
                case for case in cases
                if case.get("classname", "").endswith(f"test_{lab}")
            ]
            if not group:
                continue
            file.write_text(
                result_page(
                    f"Лабораторная № {number}. Прогон pytest",
                    group, args.junit.parent.name,
                ),
                encoding="utf-8",
            )
            driver.get(file.as_uri())
            target = ROOT / f"reports/lab-{number:02d}/pytest.png"
            driver.find_element(By.TAG_NAME, "main").screenshot(str(target))


if __name__ == "__main__":
    main()
