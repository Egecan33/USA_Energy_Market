"""Focused offline focus regressions; run after `uv run kb dashboard build`.

uv run --no-project --with playwright==1.64.1 python dashboard/tests/browser-language-focus.py
"""
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright


class LanguageFocus(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(channel="chrome", headless=True)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def setUp(self):
        self.context = self.browser.new_context(
            offline=True, viewport={"width": 1440, "height": 900}, reduced_motion="reduce"
        )
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.goto(Path("dashboard/dist/index.html").resolve().as_uri())
        self.page.wait_for_function("window.KB && KB.idx")

    def tearDown(self):
        self.context.close()
        self.assertEqual(self.errors, [])

    def route(self, route):
        self.page.evaluate("route => { location.hash = route; }", route)
        self.page.wait_for_function(
            "route => location.hash === '#' + route && "
            "document.querySelector('main h1') === document.activeElement",
            arg=route,
        )

    def assert_focused(self, locator):
        self.assertTrue(locator.evaluate("element => element === document.activeElement"))

    def test_quiz_choice_survives_fallback_removal_and_insertion(self):
        self.route("ders-kurumlar")
        for width in (1440, 360):
            self.page.set_viewport_size({"width": width, "height": 900})
            for language in ("tr", "en"):
                choice = self.page.locator(".quiz__q").nth(1).locator(".quiz__choice").nth(2)
                choice.focus()
                self.page.evaluate("language => KB.setLanguage(language)", language)
                self.assert_focused(choice)
                self.assertEqual(
                    self.page.locator(".source-language").count(), int(language == "en")
                )

    def test_completion_action_survives_fallback_removal_and_insertion(self):
        self.route("ders-kurumlar")
        for language in ("tr", "en"):
            button = self.page.locator(".lesson-done button")
            button.focus()
            self.page.evaluate("language => KB.setLanguage(language)", language)
            self.assert_focused(button)

    def test_search_escape_returns_to_remounted_filter_with_query_and_selection(self):
        self.route("sozluk")
        field = self.page.locator("main input[type=search]")
        field.fill("LMP")
        for language in ("tr", "en"):
            field.focus()
            field.evaluate("element => element.setSelectionRange(1, 3)")
            self.page.keyboard.press("Control+k")
            search = self.page.locator(".search__input")
            search.fill("PJM")
            self.page.evaluate("language => KB.setLanguage(language)", language)
            self.assertEqual(search.input_value(), "PJM")
            self.assert_focused(search)
            self.assertEqual(field.input_value(), "LMP")
            search.press("Escape")
            self.page.wait_for_function("!document.querySelector('dialog.search').open")
            self.page.wait_for_function("document.activeElement.matches('main input[type=search]')")
            self.assertEqual(
                field.evaluate("element => [element.selectionStart, element.selectionEnd]"), [1, 3]
            )
            self.assertEqual(self.page.locator("dialog.search").count(), 1)

    def test_calculator_control_and_values_survive_language_refresh(self):
        self.route("lab-lmp-3bara")
        field = self.page.locator("main input[type=number]").nth(1)
        field.fill("123")
        for language in ("tr", "en"):
            field.focus()
            self.page.evaluate("language => KB.setLanguage(language)", language)
            self.assert_focused(field)
            self.assertEqual(field.input_value(), "123")

    def test_persistent_language_selector_retains_focus(self):
        controls = ((1440, ".rail .language-select"), (360, ".topbar .language-select"))
        for width, selector in controls:
            self.page.set_viewport_size({"width": width, "height": 900})
            control = self.page.locator(selector)
            for language in ("tr", "en"):
                control.focus()
                control.select_option(language)
                self.assert_focused(control)

    def test_navigation_still_focuses_new_heading_after_search(self):
        self.route("sozluk")
        self.page.locator("main input[type=search]").focus()
        self.page.keyboard.press("Control+k")
        search = self.page.locator(".search__input")
        search.fill("PJM")
        self.page.evaluate("KB.setLanguage('tr')")
        search.press("Enter")
        self.page.wait_for_function("location.hash !== '#sozluk'")
        self.page.wait_for_function("document.activeElement === document.querySelector('main h1')")
        self.assertFalse(self.page.locator("dialog.search").evaluate("element => element.open"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
