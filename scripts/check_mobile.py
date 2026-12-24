"""Render the static site on mobile-sized Chromium and WebKit viewports.

This is a browser regression test of the actual checked-out static assets;
it does not imply a physical-device or production-service test.
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[1] / "website"
PAGES = {
    "Overview": "index.html",
    "Platform": "platform.html",
    "Engineering": "engineering.html",
    "Documentation": "docs.html",
}
VIEWPORTS = [(320, 568), (375, 667), (390, 844), (414, 896), (768, 1024), (1280, 900)]
SCENARIOS = {
    "safe": ("¥9,000", "Expected fixture output"),
    "faulty": ("¥8,000", "Unexpected fixture output"),
    "unknown": ("Unresolved", "Review required"),
}


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def check_layout(page, width, label):
    layout = page.evaluate("""() => {
      const selectors = [
        'main h1', 'main h2', 'main h3', 'main .panel', 'main .arch-node',
        'main .pipeline-node', 'main .bar-row', 'main .targets',
        'main .chart-axis', 'main .stack-bar', 'main .mini-split > span',
        'footer .footer-inner',
      ];
      const overflow = [...document.querySelectorAll(selectors.join(','))]
        .filter(el => {
          const rect = el.getBoundingClientRect();
          return rect.left < -1 || rect.right > innerWidth + 1 ||
                 el.scrollWidth > el.clientWidth + 2;
        })
        .map(el => ({ element: el.className || el.tagName,
                      text: el.innerText.slice(0, 70) }));
      return { viewport: innerWidth, document: document.documentElement.scrollWidth,
               overflow, figures: document.querySelectorAll('figure').length };
    }""")
    assert layout["viewport"] == width, (label, layout)
    assert layout["document"] <= width + 1, (label, "page overflow", layout)
    assert not layout["overflow"], (label, "clipped content", layout)
    if label.endswith("Engineering"):
        region = page.get_by_role("region", name="GitHub setup register")
        assert region.is_visible()
        if width < 720:
            assert region.evaluate("(el) => el.scrollWidth > el.clientWidth"), label
        assert region.get_attribute("tabindex") == "0", label
    if label.endswith("Platform"):
        assert page.get_by_role("img", name="40 allowed, 40 unsafe, 20 deliberately unresolved cases").is_visible()
        assert layout["figures"] >= 2, label
    if label.endswith("Overview"):
        assert layout["figures"] >= 1, label
    print(f"PASS layout {label}; {layout['figures']} figures; no page overflow", flush=True)


def run_browser(browser_type, base):
    with browser_type.launch() as browser:
        for width, height in VIEWPORTS:
            mobile = width < 1024
            with browser.new_context(
                viewport={"width": width, "height": height},
                device_scale_factor=1, is_mobile=mobile, has_touch=mobile,
                reduced_motion="reduce",
            ) as context:
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.set_default_timeout(10000)
                for label, path in PAGES.items():
                    response = page.goto(base + path, wait_until="load")
                    assert response and response.ok, (browser_type.name, width, path)
                    assert page.locator("h1").count() == 1
                    name = f"{browser_type.name} {width}x{height} {label}"
                    check_layout(page, width, name)
                    if label == "Overview":
                        for scenario, (value, state) in SCENARIOS.items():
                            button = page.locator(f'[data-case="{scenario}"]')
                            (button.tap if mobile else button.click)()
                            assert page.locator("#case-value").inner_text() == value, name
                            assert page.locator("#case-status").inner_text() == state, name
                            assert button.get_attribute("aria-pressed") == "true", name
                            assert page.locator('[data-case][aria-pressed="true"]').count() == 1
                        print(f"PASS scenario controls {name}: safe, faulty, unsupported", flush=True)
                page.goto(base + "index.html")
                for label in ("Platform", "Engineering", "Documentation", "Overview"):
                    link = page.get_by_role("navigation", name="Main navigation").get_by_role(
                        "link", name=label, exact=True)
                    (link.tap if mobile else link.click)()
                    page.wait_for_url(base + PAGES[label])
                    assert page.locator('nav [aria-current="page"]').inner_text() == label
                assert not errors, (browser_type.name, width, errors)
                print(f"PASS navigation {browser_type.name} {width}x{height}: all four pages", flush=True)


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=SITE))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{server.server_port}/"
        with sync_playwright() as playwright:
            run_browser(playwright.chromium, base)
            run_browser(playwright.webkit, base)
        print("PASS: 48 page layout checks, 36 scenario checks, 48 navigation checks across Chromium and WebKit")
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


if __name__ == "__main__":
    main()
