import re
from tempfile import TemporaryDirectory

import pytest
from selene import Browser, Config
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.support.ui import WebDriverWait

import settings as cfg


@pytest.fixture
def download_dir():
    with TemporaryDirectory(prefix="qa-download-", dir=cfg.DOWNLOAD_ROOT) as d:
        from pathlib import Path

        yield Path(d).resolve()


@pytest.fixture
def upload_dir():
    with TemporaryDirectory(prefix="qa-upload-", dir=cfg.UPLOAD_ROOT) as d:
        from pathlib import Path

        yield Path(d).resolve()


class LocalService:
    def send_remote_shutdown_command(self):
        # The owned service is terminated by Selenium after driver.quit().
        # Skip the legacy unbounded HTTP shutdown request on localhost.
        pass


class ManagedChromeService(LocalService, ChromeService):
    pass


class ManagedFirefoxService(LocalService, FirefoxService):
    pass


def make_driver(download_dir=None):
    if cfg.BROWSER == "chrome":
        options = webdriver.ChromeOptions()
        options.page_load_strategy = "eager"
        options.add_argument("--disable-quic")
        options.add_argument(f"--window-size={cfg.WIDTH},{cfg.HEIGHT}")
        if cfg.HEADLESS:
            options.add_argument("--headless=new")
        if download_dir:
            options.add_experimental_option("prefs", {
                "download.default_directory": str(download_dir),
                "download.prompt_for_download": False,
            })
        driver = webdriver.Chrome(
            options=options, service=ManagedChromeService()
        )
    elif cfg.BROWSER == "firefox":
        options = webdriver.FirefoxOptions()
        if cfg.HEADLESS:
            options.add_argument("-headless")
        if download_dir:
            options.set_preference("browser.download.folderList", 2)
            options.set_preference("browser.download.dir", str(download_dir))
            options.set_preference(
                "browser.helperApps.neverAsk.saveToDisk",
                "application/octet-stream,text/plain",
            )
        driver = webdriver.Firefox(
            options=options, service=ManagedFirefoxService()
        )
    else:
        raise ValueError("BROWSER must be chrome or firefox")
    try:
        driver.set_page_load_timeout(cfg.PAGE_TIMEOUT)
        driver.set_window_size(cfg.WIDTH, cfg.HEIGHT)
        return driver
    except Exception:
        driver.quit()
        raise


@pytest.fixture
def driver(download_dir):
    instance = make_driver(download_dir)
    try:
        yield instance
    finally:
        instance.quit()


@pytest.fixture
def visit(driver):
    return lambda path: driver.get(cfg.BASE_URL + path)


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, cfg.TIMEOUT)


@pytest.fixture(scope="session")
def selene_config():
    return Config(
        base_url=cfg.BASE_URL, driver_name=cfg.BROWSER,
        timeout=cfg.TIMEOUT, window_width=cfg.WIDTH, window_height=cfg.HEIGHT,
        reports_folder=str(cfg.ARTIFACTS / "selene"),
    )


@pytest.fixture
def selene_browser(selene_config, driver):
    return Browser(selene_config.with_(driver=driver))


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    driver = item.funcargs.get("driver")
    if report.when != "call" or not report.failed or driver is None:
        return
    folder = cfg.ARTIFACTS / "failures"
    name = re.sub(r"[^a-zA-Z0-9_.-]+", "_", item.nodeid)
    screenshot = folder / f"{name}.png"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        screenshot.write_bytes(driver.get_screenshot_as_png())
    except Exception as exc:
        report.sections.append(("Screenshot", str(exc)))
        return
    html = item.config.pluginmanager.getplugin("html")
    if html:
        import base64

        extras = list(getattr(report, "extras", []))
        encoded = base64.b64encode(screenshot.read_bytes()).decode("ascii")
        extras.append(html.extras.png(encoded, name="Browser on failure"))
        report.extras = extras
