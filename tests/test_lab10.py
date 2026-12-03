from statistics import median
from time import perf_counter

from pages.large import LargePage


def test_deep_search_comparison(driver, visit):
    page = LargePage(driver, visit).open()
    expected_ids = set()
    for strategy in page.LOCATORS:
        target = page.locate(strategy)
        expected_ids.add(target.id)
        assert target.text == page.LABEL

    timings = {name: [] for name in page.LOCATORS}
    names = list(timings)
    for attempt in range(15):
        # Rotate order so no strategy always runs first.
        for name in names[attempt % 3:] + names[:attempt % 3]:
            started = perf_counter()
            result = page.locate(name)
            timings[name].append((perf_counter() - started) * 1000)
            assert result.id in expected_ids

    assert len(expected_ids) == 1
    for name, samples in timings.items():
        elapsed = median(samples)
        print(f"{name}: median {elapsed:.2f} ms; "
              f"min {min(samples):.2f} ms; max {max(samples):.2f} ms")
        # Two seconds allows WebDriver overhead on a loaded workstation.
        assert elapsed < 2_000
