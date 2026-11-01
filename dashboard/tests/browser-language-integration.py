"""Offline Chrome regressions for language/lab/map integration.

Build first, then run:
uv run --no-project --with playwright==1.64.1 python dashboard/tests/browser-language-integration.py
"""

import unittest
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


class LanguageIntegration(unittest.TestCase):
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
            offline=True, viewport={"width": 360, "height": 800}, reduced_motion="reduce"
        )
        self.context.add_init_script("""(() => {
            const NativeObserver = window.ResizeObserver;
            window.integrationObservers = new Set();
            window.ResizeObserver = class extends NativeObserver {
                observe(...args) {
                    window.integrationObservers.add(this);
                    return super.observe(...args);
                }
                disconnect() {
                    window.integrationObservers.delete(this);
                    return super.disconnect();
                }
            };
            const add = window.addEventListener.bind(window);
            const remove = window.removeEventListener.bind(window);
            window.integrationResizeListeners = new Set();
            window.addEventListener = (type, listener, ...args) => {
                if (type === 'resize') window.integrationResizeListeners.add(listener);
                return add(type, listener, ...args);
            };
            window.removeEventListener = (type, listener, ...args) => {
                if (type === 'resize') window.integrationResizeListeners.delete(listener);
                return remove(type, listener, ...args);
            };
        })()""")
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

    def switch(self, language):
        self.page.evaluate("language => KB.setLanguage(language)", language)

    def assert_focused(self, locator):
        expect(locator).to_be_focused()

    def test_embedded_calculator_language_does_not_relabel_fallback_source(self):
        self.route("ders-lmp-bilesenleri")
        article = self.page.locator("article.lesson")
        for language in ("en", "tr", "en"):
            self.switch(language)
            self.assertEqual(article.get_attribute("lang"), "tr")
            field = article.locator(".lab input[type=number]").first
            self.assertEqual(field.evaluate("el => el.closest('[lang]').lang"), language)

    def test_calculator_language_overrides_either_source_language_including_errors(self):
        for language, source_language in (("en", "tr"), ("tr", "en")):
            self.switch(language)
            self.page.evaluate(
                """sourceLanguage => {
                const source = KB.h('article', {id: 'integration-source', lang: sourceLanguage});
                const good = KB.h('div'); const missing = KB.h('div');
                source.append(good, missing); document.querySelector('main').append(source);
                KB.mountLab(good, 'spark-spread'); KB.mountLab(missing, 'missing-lab');
            }""",
                source_language,
            )
            source = self.page.locator("#integration-source")
            self.assertEqual(source.get_attribute("lang"), source_language)
            self.assertEqual(
                source.locator("input").first.evaluate("el => el.closest('[lang]').lang"), language
            )
            self.assertEqual(
                source.locator(".lab-missing").evaluate("el => el.closest('[lang]').lang"), language
            )
            source.evaluate("el => el.remove()")

    def check_chart_focus(self, summary):
        self.route("lab-iki-uzlastirma")
        charts = self.page.locator("main .chart:has(.chart__svg)")
        self.assertEqual(charts.count(), 2)
        control = charts.nth(1).locator("summary" if summary else ".chart__svg")
        if summary:
            control.click()
            self.assertTrue(charts.nth(1).locator("details").evaluate("el => el.open"))
        else:
            control.focus()
            control.press("ArrowRight")
        previous = control.get_attribute("data-focus-key")
        cursor = (
            charts.nth(1).locator(".chart__readout-x").inner_text().split(": ")[-1]
            if not summary
            else None
        )
        for language in ("tr", "en"):
            self.switch(language)
            self.assert_focused(control)
            self.assertEqual(control.get_attribute("data-focus-key"), previous)
            if summary:
                self.assertTrue(charts.nth(1).locator("details").evaluate("el => el.open"))
                self.assertFalse(charts.first.locator("details").evaluate("el => el.open"))
            else:
                readout = charts.nth(1).locator(".chart__readout")
                self.assertTrue(readout.is_visible())
                current = charts.nth(1).locator(".chart__readout-x").inner_text().split(": ")[-1]
                self.assertEqual(current.replace(",", "."), cursor.replace(",", "."))
                control.press("ArrowRight")
                cursor = charts.nth(1).locator(".chart__readout-x").inner_text().split(": ")[-1]
                self.assertNotEqual(cursor, current)
                self.assertTrue(readout.is_visible())

        # Initial ResizeObserver delivery and later responsive redraws must both
        # preserve the same semantic chart control after the language remount.
        before_width = self.page.locator(".chart__svg").first.get_attribute("width")
        self.page.set_viewport_size({"width": 768, "height": 800})
        self.page.wait_for_function(
            "width => document.querySelector('.chart__svg').getAttribute('width') !== width",
            arg=before_width,
        )
        self.assert_focused(control)

    def test_second_chart_svg_preserves_focus_and_keyboard_readout(self):
        self.check_chart_focus(False)

    def test_second_chart_table_summary_preserves_focus_and_disclosure(self):
        self.check_chart_focus(True)

    def test_chart_focus_and_inputs_are_separate_across_instances(self):
        self.page.evaluate("""() => KB.route('integration-labs', {
            nav: 'pano', title: 'Integration', render(main) {
                main.append(KB.h('h1', null, 'Integration'));
                const stops = [0, 1].map(index => {
                    const host = KB.h('div', {'data-integration-instance': index});
                    main.append(host);
                    return KB.mountLab(host, 'iki-uzlastirma', {
                        instanceKey: `integration:${index}`
                    });
                });
                return () => stops.forEach(stop => stop());
            }
        })""")
        self.route("integration-labs")
        instances = self.page.locator("[data-integration-instance]")
        instances.first.locator("input[type=number]").first.fill("123")
        other = instances.nth(1).locator("input[type=number]").first.input_value()
        control = instances.nth(1).locator("summary").nth(1)
        control.click()
        for language in ("tr", "en"):
            self.switch(language)
            self.assert_focused(control)
            self.assertEqual(
                instances.first.locator("input[type=number]").first.input_value(), "123"
            )
            self.assertEqual(
                instances.nth(1).locator("input[type=number]").first.input_value(), other
            )
            keys = self.page.locator("main [data-focus-key]").evaluate_all(
                "els => els.map(el => el.dataset.focusKey)"
            )
            self.assertEqual(len(keys), len(set(keys)))
        # A real navigation invalidates the old route's semantic focus restoration.
        self.page.evaluate(
            "window.integrationRestoreFocus = KB.captureFocus(document.activeElement)"
        )
        self.route("sozluk")
        self.assertFalse(self.page.evaluate("window.integrationRestoreFocus()"))
        self.assert_focused(self.page.locator("main h1"))

    def test_blank_drafts_hide_results_show_localized_problem_and_allow_real_reset(self):
        for route in ("lab-spark-spread", "lab-lmp-3bara"):
            self.route(route)
            for language in ("en", "tr"):
                self.switch(language)
                field = self.page.locator("main input[type=number]").first
                default = field.input_value()
                field.fill("")
                self.assertEqual(field.get_attribute("aria-invalid"), "true")
                self.assertFalse(self.page.locator(".lab__outputs").is_visible())
                problem = self.page.locator(".lab__problem")
                self.assertTrue(problem.is_visible())
                self.assertTrue(problem.inner_text().strip())
                reset = self.page.locator(".lab__example button")
                self.assertTrue(reset.is_visible())
                self.switch("tr" if language == "en" else "en")
                self.assertEqual(field.input_value(), "")
                self.assertFalse(self.page.locator(".lab__outputs").is_visible())
                self.assertTrue(problem.is_visible())
                self.assertTrue(reset.is_visible())
                # Playwright's click checks visibility/actionability, unlike fake DOM dispatch.
                reset.click()
                self.assertEqual(field.input_value(), default)
                self.assertTrue(self.page.locator(".lab__outputs").is_visible())
                self.assertFalse(problem.is_visible())
                self.assertFalse(reset.is_visible())

    def test_valid_edit_and_preset_clear_draft_state_without_leaking_to_other_lab(self):
        self.route("lab-spark-spread")
        field = self.page.locator("main input[type=number]").first
        default = field.input_value()
        field.fill("")
        self.switch("tr")
        field.fill(default)
        self.assertEqual(field.get_attribute("aria-invalid"), "false")
        self.assertTrue(self.page.locator(".lab__outputs").is_visible())
        self.assertFalse(self.page.locator(".lab__problem").is_visible())
        field.fill("")
        self.page.locator(".lab__presets button").first.click()
        self.assertTrue(self.page.locator(".lab__outputs").is_visible())
        self.assertFalse(self.page.locator(".lab__problem").is_visible())
        self.assertNotEqual(field.input_value(), "")
        self.route("lab-lmp-3bara")
        self.assertTrue(self.page.locator(".lab__outputs").is_visible())
        self.assertFalse(self.page.locator(".lab__problem").is_visible())

    def test_map_expansion_and_list_disclosure_survive_language_refresh(self):
        self.route("sozluk")
        self.route("pano")
        self.page.wait_for_selector(".cm-toggle")
        toggle = self.page.locator(".cm-toggle").nth(2)
        track_id = toggle.get_attribute("data-key")
        toggle.click()
        summary = self.page.locator(".cmap__list summary")
        summary.click()
        progress = self.page.evaluate("localStorage.getItem('kb-progress-v1')")
        resources = self.page.evaluate(
            "[integrationObservers.size, integrationResizeListeners.size]"
        )
        for language in ("tr", "en", "tr", "en"):
            self.switch(language)
            toggle = self.page.locator(f'.cm-toggle[data-key="{track_id}"]')
            self.assertEqual(toggle.get_attribute("aria-expanded"), "true")
            self.assertTrue(self.page.locator(".cmap__list").evaluate("el => el.open"))
            self.assertEqual(self.page.locator(".cmap").count(), 1)
            self.assertEqual(
                self.page.evaluate("[integrationObservers.size, integrationResizeListeners.size]"),
                resources,
            )
            self.assertEqual(self.page.evaluate("localStorage.getItem('kb-progress-v1')"), progress)
        # Clicks after repeated remounts still toggle exactly once in each direction.
        toggle.click()
        self.assertEqual(toggle.get_attribute("aria-expanded"), "false")
        toggle.click()
        self.assertEqual(toggle.get_attribute("aria-expanded"), "true")
        summary.click()
        self.switch("tr")
        self.assertFalse(self.page.locator(".cmap__list").evaluate("el => el.open"))

    def test_map_reconciles_expanded_ids_when_available_tracks_change(self):
        self.route("sozluk")
        self.route("pano")
        self.page.wait_for_selector(".cm-toggle")
        toggle = self.page.locator(".cm-toggle").nth(2)
        track_id = toggle.get_attribute("data-key")
        toggle.click()
        self.page.evaluate(
            """id => {
            window.integrationTracks = KB.data.tracks;
            KB.data.tracks = KB.data.tracks.filter(track => track.id !== id);
            KB.refreshView({reason: 'language', focus: false});
        }""",
            track_id,
        )
        self.assertEqual(self.page.locator(f'.cm-toggle[data-key="{track_id}"]').count(), 0)
        self.page.evaluate("""() => {
            KB.data.tracks = window.integrationTracks;
            KB.refreshView({reason: 'language', focus: false});
        }""")
        self.assertEqual(
            self.page.locator(f'.cm-toggle[data-key="{track_id}"]').get_attribute("aria-expanded"),
            "false",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
