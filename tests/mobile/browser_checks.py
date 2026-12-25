"""Opt-in Playwright checks for the public pages. See docs/mobile-testing.md."""

from pathlib import Path
from threading import Thread
from urllib.parse import urljoin

import pytest
from flask import Flask, render_template
from playwright.sync_api import expect, sync_playwright
from werkzeug.serving import make_server


@pytest.fixture(scope="module")
def site():
    # Render the public templates without importing the database or Auth0 client.
    root = Path(__file__).resolve().parents[2] / "saythanks"
    app = Flask(__name__, root_path=str(root))

    @app.route("/")
    def index():
        return render_template("index.htm.j2")

    @app.route("/thanks")
    def thanks():
        return render_template("thanks.htm.j2")

    @app.route("/service-worker.js")
    def service_worker():
        return app.send_static_file("service-worker.js")

    @app.after_request
    def local_assets_only(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self' 'unsafe-inline' data:"
        )
        return response

    with make_server("127.0.0.1", 0, app, threaded=True) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            thread.join()


@pytest.fixture(params=["Pixel 5", "iPhone 13"])
def page(request):
    with sync_playwright() as playwright:
        device = playwright.devices[request.param]
        engine = getattr(playwright, device["default_browser_type"])
        browser = engine.launch()
        try:
            yield browser.new_page(**device)
        finally:
            browser.close()


def test_mobile_home(page, site):
    assert page.goto(site).ok
    expect(page.locator("#network-status")).to_have_text("Online")
    width = page.evaluate("document.documentElement.clientWidth")
    assert width == page.viewport_size["width"]
    assert page.evaluate("document.documentElement.scrollWidth") <= width

    button = page.locator(".content button.button-primary")
    expect(button).to_be_visible()
    box = button.bounding_box()
    assert box["height"] >= 44
    assert 0 <= box["x"] and box["x"] + box["width"] <= width


def test_manifest(page, site):
    assert page.goto(site).ok
    url = page.locator('link[rel="manifest"]').evaluate("link => link.href")
    assert url.startswith(site + "/")
    response = page.request.get(url)
    assert response.ok
    manifest = response.json()
    assert manifest["name"]
    assert urljoin(url, manifest["scope"]) == site + "/"
    assert manifest["display"] == "standalone"
    assert urljoin(url, manifest["start_url"]) == site + "/"
    touch_icon = page.locator('link[rel="apple-touch-icon"]')
    icons = {"180x180": touch_icon.evaluate("link => link.href")}
    for icon in manifest["icons"]:
        if icon["sizes"] in ("192x192", "512x512"):
            icons[icon["sizes"]] = urljoin(url, icon["src"])

    for size in (180, 192, 512):
        icon_url = icons[f"{size}x{size}"]
        assert icon_url.startswith(site + "/")
        assert page.goto(icon_url).ok
        dimensions = page.locator("img").evaluate(
            "img => [img.naturalWidth, img.naturalHeight]"
        )
        assert dimensions == [size, size]


def test_offline_navigation(page, site):
    assert page.goto(site).ok
    page.evaluate("""() => {
        const sw = navigator.serviceWorker;
        if (sw.controller) return;
        return new Promise((resolve, reject) => {
            const timer = setTimeout(() => reject(Error("No controller")), 10000);
            sw.addEventListener("controllerchange", () => {
                clearTimeout(timer);
                resolve();
            }, {once: true});
        });
    }""")
    page.context.set_offline(True)
    expect(page.locator("#network-status")).to_have_text("Offline")
    page.goto(site + "/thanks")
    expect(page.locator("#delivery-status")).to_be_visible()
    page.goto(site + "/never-visited")
    expect(page.get_by_role("heading", name="You are offline")).to_be_visible()
