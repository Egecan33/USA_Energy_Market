"""Offline browser regression check. Run with uv --no-project --with playwright==1.64.1.

Uses an isolated headless Chrome context. Does not change repository content or user browser state.
"""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HTML = Path(sys.argv[1] if len(sys.argv) > 1 else "dashboard/dist/index.html").resolve()


def route(page, value):
    page.evaluate("(value)=>{location.hash=value}", value)
    page.wait_for_timeout(35)
    assert page.locator("main h1").count(), f"{value}: missing heading"
    state = page.evaluate("""() => ({
      problem: KB.dataProblem,
      error: [...document.querySelectorAll('main h1')].some(e =>
        ['Unable to open this view','Bu görünüm açılamadı'].includes(e.textContent)),
      overflow: document.documentElement.scrollWidth > innerWidth + 1,
      math: document.querySelectorAll('main .katex-error').length
    })""")
    assert not any(state.values()), (value, state)


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    context = browser.new_context(
        offline=True, viewport={"width": 360, "height": 800}, reduced_motion="reduce"
    )
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(HTML.as_uri())
    page.wait_for_function("window.KB && KB.idx")
    routes = page.evaluate("""() => [
      'pano','laboratuvar','piyasalar','veri','rehberler','sozluk','kutuphane','kanit','nasil',
      ...KB.data.labs.map(x=>'lab-'+x.id), ...KB.data.markets.map(x=>'piyasa-'+x.id),
      ...KB.data.atlas.systems.map(x=>'veri-'+x.id)
    ]""")
    count = 0
    for width in (360, 768, 1440):
        page.set_viewport_size({"width": width, "height": 900})
        for theme in ("light", "dark"):
            page.evaluate("(theme)=>KB.theme.set(theme)", theme)
            for language in ("en", "tr"):
                page.evaluate("(language)=>KB.setLanguage(language)", language)
                for value in routes:
                    route(page, value)
                    count += 1
                print(f"checked {width}px {theme} {language}: {len(routes)} routes", flush=True)
    page.set_viewport_size({"width": 360, "height": 800})
    page.evaluate("KB.theme.set('dark')")
    lessons = page.evaluate("Object.keys(KB.data.lessons)")
    for language in ("en", "tr"):
        page.evaluate("(language)=>KB.setLanguage(language)", language)
        for lesson in lessons:
            route(page, "ders-" + lesson)
            actual = page.evaluate("(id)=>KB.data.lessons[id].contentLanguage", lesson)
            assert page.locator("article.lesson").get_attribute("lang") == actual
        print(f"checked {len(lessons)} lessons in {language}", flush=True)
    route(page, "pano")
    for _ in range(10):
        page.evaluate("KB.setLanguage(KB.language==='en'?'tr':'en')")
        assert page.locator(".language-select").count() == 3
        assert page.locator(".nav-list").count() == 2
    page.set_viewport_size({"width": 1440, "height": 900})
    page.locator(".rail .language-select").select_option("en")
    assert page.evaluate("KB.language") == "en"
    assert page.locator("html").get_attribute("lang") == "en"
    page.screenshot(path="/private/tmp/usa-language-desktop.png", full_page=True)
    page.set_viewport_size({"width": 360, "height": 800})
    page.screenshot(path="/private/tmp/usa-language-mobile.png", full_page=True)
    assert not errors, errors
    context.close()
    browser.close()
print(
    json.dumps(
        {
            "route_combinations": count,
            "lesson_combinations": len(lessons) * 2,
            "page_errors": len(errors),
        }
    )
)
