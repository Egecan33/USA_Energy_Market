"""Check the first published English lesson batch in actual offline Chrome.

Build first; run with uv run --no-project --with playwright==1.64.1 python <this file>.
"""

import unittest
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

LESSONS = ("kurumlar", "piyasa-haritasi", "para-akisi", "nodal-tek-fiyat")


class EnglishLessons(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(channel="chrome", headless=True)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def setUp(self):
        self.context = self.browser.new_context(offline=True, reduced_motion="reduce")
        self.page = self.context.new_page()
        self.errors = []
        self.page.on("pageerror", lambda error: self.errors.append(str(error)))
        self.page.goto(Path("dashboard/dist/index.html").resolve().as_uri())
        self.page.wait_for_function("window.KB && KB.idx")

    def tearDown(self):
        self.context.close()
        self.assertEqual(self.errors, [])

    def route(self, lesson):
        self.page.evaluate("id => { location.hash = 'ders-' + id; }", lesson)
        self.page.wait_for_function(
            "id => location.hash === '#ders-' + id && "
            "document.querySelector('main h1') === document.activeElement",
            arg=lesson,
        )

    def switch(self, language):
        self.page.evaluate("language => KB.setLanguage(language)", language)
        expect(self.page.locator("html")).to_have_attribute("lang", language)

    def test_actual_variants_math_bibliography_and_mobile_layout(self):
        combinations = 0
        for width in (360, 768, 1440):
            self.page.set_viewport_size({"width": width, "height": 900})
            for theme in ("light", "dark"):
                self.page.evaluate("theme => KB.theme.set(theme)", theme)
                for language in ("en", "tr"):
                    self.switch(language)
                    for lesson in LESSONS:
                        self.route(lesson)
                        article = self.page.locator("article.lesson")
                        expect(article).to_have_attribute("lang", language)
                        self.assertEqual(article.locator(".source-language").count(), 0)
                        self.assertEqual(article.locator(".katex-error").count(), 0)
                        self.assertGreater(article.locator(".katex").count(), 0)
                        self.assertEqual(article.locator(".quiz__q").count(), 5)
                        sources = article.locator(".sources li")
                        self.assertGreater(sources.count(), 0)
                        self.assertTrue(all(value == "tr" for value in sources.evaluate_all(
                            "items => items.map(item => item.lang)"
                        )))
                        self.assertTrue(all(href.startswith(("https://", "http://")) for href in
                                            article.locator(".sources li a").evaluate_all(
                                                "items => items.map(item => item.href)"
                                            )))
                        expect(article.locator(".sources")).to_have_attribute("lang", language)
                        self.assertFalse(self.page.evaluate(
                            "document.documentElement.scrollWidth > innerWidth + 1"
                        ), (lesson, language, width, theme))
                        combinations += 1
        self.assertEqual(combinations, 48)

    def test_quiz_selection_and_explanation_survive_language_switch_and_reload(self):
        for lesson in LESSONS:
            self.switch("en")
            self.route(lesson)
            answer = self.page.evaluate("id => KB.data.lessons[id].quiz[0].answer", lesson)
            self.page.locator(".quiz__q").first.locator("button").nth(answer).click()
            for language in ("tr", "en"):
                self.switch(language)
                question = self.page.locator(".quiz__q").first
                expect(question).to_have_attribute("lang", language)
                expect(question.locator("button").nth(answer)).to_have_attribute(
                    "aria-pressed", "true"
                )
                expect(question.locator(".quiz__why")).to_be_visible()
                self.assertEqual(self.page.evaluate(
                    "id => KB.progress.answer(id, 0)", lesson
                ), answer)
            self.page.reload()
            self.page.wait_for_function("window.KB && KB.idx")
            expect(self.page.locator(".quiz__q").first.locator("button").nth(answer)).to_have_attribute(
                "aria-pressed", "true"
            )

    def test_untranslated_lesson_still_shows_explicit_turkish_fallback(self):
        self.switch("en")
        self.route("lmp-bilesenleri")
        article = self.page.locator("article.lesson")
        expect(article).to_have_attribute("lang", "tr")
        expect(article.locator(".source-language")).to_be_visible()
        self.assertEqual(self.page.evaluate(
            "Object.values(KB.rawData.lessons).filter(lesson => lesson.en).length"
        ), 4)


if __name__ == "__main__":
    unittest.main()
