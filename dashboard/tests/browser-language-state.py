"""Offline language/state regression; use uv --no-project --with playwright==1.64.1.

Run from the repository root after building the dashboard. Uses isolated headless Chrome.
"""

from pathlib import Path

from playwright.sync_api import sync_playwright

URL = Path("dashboard/dist/index.html").resolve().as_uri()


def go(page, route):
    page.evaluate("(route)=>{location.hash=route}", route)
    page.wait_for_timeout(60)
    assert page.locator("main h1").count(), route
    assert not page.locator("main").get_by_text("Unable to open this view", exact=True).count(), (
        route
    )
    assert not page.locator("main").get_by_text("Bu görünüm açılamadı", exact=True).count(), route


def switch(page, lang):
    page.locator(".topbar select").select_option(lang)
    assert page.evaluate("KB.language") == lang
    assert page.locator("html").get_attribute("lang") == lang


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    context = browser.new_context(offline=True, viewport={"width": 360, "height": 800})
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL)
    page.wait_for_function("window.KB && KB.idx")
    assert page.evaluate("KB.language") == "en"
    go(page, "ders-kurumlar")
    assert page.locator("article.lesson").get_attribute("lang") == "tr"
    assert page.locator(".source-language").count()
    page.locator(".quiz__choice").first.click()
    page.locator(".lesson-done button").click()
    before = page.evaluate("localStorage.getItem('kb-progress-v1')")
    page.evaluate("KB.theme.set('dark');window.scrollTo(0,1600)")
    top = page.evaluate("scrollY")
    switch(page, "tr")
    assert page.evaluate("localStorage.getItem('kb-progress-v1')") == before
    assert page.locator(".quiz__choice[aria-pressed=true]").count() == 1
    assert page.locator(".lesson-done button").get_attribute("aria-pressed") == "true"
    assert abs(page.evaluate("scrollY") - top) < 2
    switch(page, "en")
    assert page.evaluate("localStorage.getItem('kb-progress-v1')") == before
    assert page.evaluate("KB.theme.value") == "dark"
    assert page.locator(".source-language").count()
    assert page.locator(".quiz__choice[aria-pressed=true]").count() == 1
    print("quiz/completion/theme/scroll preserved")
    page.evaluate("KB.search.open()")
    page.locator(".search__input").fill("PJM")
    count = page.locator(".search__row").count()
    assert count
    page.evaluate("KB.setLanguage('tr')")
    assert page.locator("dialog.search").evaluate("(el)=>el.open")
    assert page.locator(".search__input").input_value() == "PJM"
    assert page.locator(".search__row").count()
    page.locator(".search__input").press("Escape")
    print("open search and query preserved")
    go(page, "sozluk")
    page.locator("main input[type=search]").fill("LMP")
    count = page.locator(".rows > li").count()
    assert count
    switch(page, "en")
    assert page.locator("main input[type=search]").input_value() == "LMP"
    assert page.locator(".rows > li").count() == count
    print("glossary filter preserved")
    go(page, "lab-lmp-3bara")
    first = page.locator("main input[type=number]").first
    first.fill("25")
    first.dispatch_event("input")
    table = page.locator("details.chart__table").first
    if table.count():
        table.locator("summary").click()
        assert table.evaluate("(el)=>el.open")
    switch(page, "tr")
    assert page.locator("main input[type=number]").first.input_value() == "25"
    if table.count():
        assert table.evaluate("(el)=>el.open")
    switch(page, "en")
    assert page.locator("main input[type=number]").first.input_value() == "25"
    print("calculator inputs/table preserved")
    page.reload()
    page.wait_for_function("window.KB && KB.idx")
    assert page.evaluate("KB.language") == "en"
    assert page.evaluate('KB.progress.isDone("kurumlar")')
    print("reload language/progress persisted")
    assert not errors, errors
    context.close()
    for blocked, native in [(True, True), (False, False)]:
        c = browser.new_context(offline=True, viewport={"width": 360, "height": 800})
        if blocked:
            c.add_init_script(
                "Object.defineProperty(window,'localStorage',{get(){"
                "throw new DOMException('blocked','SecurityError')}})"
            )
        if not native:
            c.add_init_script("window.DecompressionStream=undefined")
        page = c.new_page()
        errs = []
        page.on("pageerror", lambda e, errors_for_page=errs: errors_for_page.append(str(e)))
        page.goto(URL)
        page.wait_for_function("window.KB && KB.idx")
        assert page.evaluate("KB.language") == "en"
        assert not page.evaluate("KB.dataProblem")
        switch(page, "tr")
        switch(page, "en")
        assert page.evaluate("Object.keys(KB.data.lessons).length") == 71
        assert not errs, errs
        print("blocked storage" if blocked else "offline inflater fallback", "passed")
        c.close()
    browser.close()
print("core browser cases passed")
