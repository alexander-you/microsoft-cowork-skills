"""Tests for skills/whatsapp-utility-template/scripts/validate_template.py.

Run from the repository root:  python3 -m unittest discover -s tests
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "whatsapp-utility-template")
SCRIPT = os.path.join(SKILL, "scripts", "validate_template.py")

_spec = importlib.util.spec_from_file_location("validate_template", SCRIPT)
vt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vt)


def check(data, source="json"):
    return vt.validate(vt.normalize(data, source=source))


def check_text(body, language="en_US", **extra):
    data = {"body": body, "language": language}
    data.update(extra)
    return check(data, source="text")


def codes(report, *severities):
    return {f["code"] for f in report.findings if not severities or f["severity"] in severities}


def problems(report):
    return sorted((f["severity"], f["code"], f.get("evidence")) for f in report.findings
                  if f["severity"] in ("error", "warning"))


GOOD_EN = {
    "name": "order_shipped", "language": "en_US", "category": "UTILITY",
    "body": {"text": "Hi {{1}}, order {{2}} has shipped with {{3}}. Expected delivery: {{4}}. Tap below to track it.",
             "examples": ["Noa", "ORD-48213", "DHL Express", "14 March 2027"]},
    "buttons": [{"type": "URL", "text": "Track order", "url": "https://example.com/track/{{1}}",
                 "example": "https://example.com/track/ORD-48213"}],
}

GOOD_HE = {
    "name": "order_shipped_he", "language": "he", "category": "UTILITY",
    "body": {"text": "שלום {{1}}, הזמנה {{2}} יצאה למשלוח עם {{3}}. מועד מסירה משוער: {{4}}. "
                     "אפשר לעקוב אחרי המשלוח בכפתור למטה.",
             "examples": ["נועה", "IL-48213", "דואר ישראל", "14/03/2027"]},
    "buttons": [{"type": "URL", "text": "מעקב משלוח", "url": "https://example.co.il/track/{{1}}",
                 "example": "https://example.co.il/track/IL-48213"}],
}

PLAIN = "Hi {{1}}, your order {{2}} is confirmed. Thanks for shopping with us."


class CleanTemplates(unittest.TestCase):
    def test_good_templates_have_no_errors_or_warnings(self):
        for data in (GOOD_EN, GOOD_HE):
            with self.subTest(data["name"]):
                self.assertEqual(problems(check(data)), [])

    def test_uppercase_api_response_payload_is_accepted(self):
        payload = {
            "name": "order_update", "language": "en_US", "category": "UTILITY", "parameter_format": "NAMED",
            "components": [
                {"type": "BODY", "text": "Hi {{first_name}}, order {{order_id}} is confirmed. Thanks.",
                 "example": {"body_text_named_params": [{"param_name": "first_name", "example": "Noa"},
                                                        {"param_name": "order_id", "example": "ORD-48213"}]}},
                {"type": "BUTTONS", "buttons": [{"type": "QUICK_REPLY", "text": "Thanks"}]},
            ],
        }
        self.assertEqual(problems(check(payload)), [])


class Variables(unittest.TestCase):
    def test_variable_position_and_numbering_errors(self):
        cases = {
            "leading_variable": "{{1}}, your order is confirmed. Thanks.",
            "trailing_variable": "Hi there, your order number is {{1}}",
            "non_sequential": "Hi {{1}}, your order {{3}} is confirmed. Thanks.",
            "mixed_variable_formats": "Hi {{name}}, your order {{1}} is confirmed. Thanks.",
            "variable_format": "Hi {{first name}}, your order is confirmed. Thanks.",
            "braces": "Hi {{1}, your order is confirmed. Thanks.",
        }
        for code, body in cases.items():
            with self.subTest(code):
                self.assertIn(code, codes(check_text(body), "error"))

    def test_variable_before_final_period_is_only_a_warning(self):
        report = check_text("Hi {{1}}, your order number is {{2}}.")
        self.assertIn("trailing_variable_soft", codes(report, "warning"))
        self.assertNotIn("trailing_variable", codes(report))

    def test_hebrew_prefix_glued_to_variable(self):
        report = check_text("שלום {{1}}, התור שלך נקבע ב{{2}} בשעה {{3}}. נתראה בקרוב.", language="he")
        self.assertIn("hebrew_glued_variable", codes(report, "warning"))

    def test_header_allows_one_variable_and_footer_none(self):
        report = check_text(PLAIN, header="Order {{1}} for {{2}}", footer="Ref {{1}}")
        self.assertIn("too_many_variables", codes(report, "error"))
        self.assertIn("footer_variable", codes(report, "error"))


class Samples(unittest.TestCase):
    def test_json_input_requires_samples_but_text_input_only_notes_it(self):
        self.assertIn("missing_sample", codes(check({"language": "en_US", "body": PLAIN}), "error"))
        report = check_text(PLAIN)
        self.assertIn("samples_not_checked", codes(report, "info"))
        self.assertNotIn("missing_sample", codes(report))

    def test_api_payload_without_example_is_an_error(self):
        payload = {"language": "en_US", "components": [{"type": "BODY", "text": PLAIN}]}
        self.assertIn("missing_sample", codes(check(payload), "error"))

    def test_named_samples(self):
        def payload(params, fmt="named"):
            data = {"language": "en_US", "components": [{
                "type": "body", "text": "Hi {{first_name}}, order {{order_id}} is confirmed. Thanks.",
                "example": {"body_text_named_params": params}}]}
            if fmt:
                data["parameter_format"] = fmt
            return data
        both = [{"param_name": "first_name", "example": "Noa"}, {"param_name": "order_id", "example": "ORD-48213"}]
        self.assertEqual(problems(check(payload(both))), [])
        self.assertIn("missing_sample", codes(check(payload(both[:1])), "error"))
        self.assertIn("parameter_format_missing", codes(check(payload(both, fmt=None)), "warning"))

    def test_placeholder_samples_are_flagged(self):
        data = {"language": "en_US", "body": {"text": PLAIN, "examples": ["test", "ORD-48213"]}}
        self.assertIn("weak_sample", codes(check(data), "warning"))


class Buttons(unittest.TestCase):
    def check_buttons(self, buttons):
        return check_text(PLAIN, buttons=buttons)

    def test_button_rules(self):
        url = {"type": "URL", "text": "View order", "url": "https://example.com/o"}
        quick = {"type": "QUICK_REPLY", "text": "Thanks"}
        cases = {
            "button_grouping": [quick, url, dict(quick, text="Help")],
            "button_label_length": [dict(quick, text="x" * 41)],
            "url_variable_position": [dict(url, url="https://example.com/{{1}}/track")],
            "button_type_limit": [dict(url, text="A"), dict(url, text="B"), dict(url, text="C")],
            "phone_country_code": [{"type": "PHONE_NUMBER", "text": "Call us", "phone_number": "03-1234567"}],
        }
        for code, buttons in cases.items():
            with self.subTest(code):
                self.assertIn(code, codes(self.check_buttons(buttons), "error"))

    def test_button_warnings(self):
        cases = {
            "phone_trunk_zero": {"type": "PHONE_NUMBER", "text": "Call us", "phone_number": "+972031234567"},
            "wording_sales_cta": {"type": "URL", "text": "Shop now", "url": "https://example.com/shop"},
            "url_shortener": {"type": "URL", "text": "View order", "url": "https://bit.ly/abc123"},
        }
        for code, button in cases.items():
            with self.subTest(code):
                self.assertIn(code, codes(self.check_buttons([button]), "warning"))


class Wording(unittest.TestCase):
    def assert_flagged(self, body, code, language="en_US"):
        self.assertIn(code, codes(check_text(body, language=language), "warning"), body)

    def assert_clean(self, body, language="en_US"):
        self.assertEqual(problems(check_text(body, language=language)), [], body)

    def test_english_signals_and_false_friends(self):
        self.assert_flagged("Hi {{1}}, enjoy 20% off your next order. Thanks.", "wording_offer")
        self.assert_flagged("Hi {{1}}, order {{2}} shipped. Shop before it sells out. Thanks.", "wording_urgency")
        self.assert_flagged("Hi {{1}}, our festive collection is here for you. Thanks.", "wording_upsell")
        self.assert_flagged("Hi {{1}}, please reply with your card number to verify. Thanks.", "wording_sensitive")
        self.assert_flagged("Hi {{1}}, your verification code is {{2}}. It expires soon.", "wording_otp")
        self.assert_clean("Hi {{1}}, for help with order {{2}}, call our toll-free line. Feel free to reply.")
        self.assert_clean("Hi {{1}}, the password for account {{2}} was changed. Contact us if this wasn't you.")
        self.assert_clean("Hi {{1}}, an item in order {{2}} is sold out, so we refunded it. Sorry for the trouble.")
        self.assert_clean("Hi {{1}}, order {{2}} is ready at the collection point on {{3}}. Bring your ID.")

    def test_hebrew_signals_and_false_friends(self):
        self.assert_flagged("שלום {{1}}, יש לנו מבצע מיוחד עבורך השבוע. תודה.", "wording_offer", "he")
        self.assert_flagged("שלום {{1}}, שדרגו עכשיו את המנוי שלכם. תודה.", "wording_upsell", "he")
        self.assert_flagged("שלום {{1}}, הוספנו קרדיט של {{2}} לחשבון. תודה על הסבלנות.", "wording_credit", "he")
        self.assert_flagged("שלום {{1}}, קיבלת זיכוי של {{2}} לקנייה הבאה. תודה.", "wording_credit", "he")
        self.assert_clean("שלום {{1}}, בהנחה שהפרטים נכונים, ההזמנה {{2}} תישלח מחר. תודה.", "he")
        self.assert_clean("שלום {{1}}, אנו מבצעים עבודות תחזוקה בתאריך {{2}}. אין צורך לעשות דבר.", "he")
        self.assert_clean("שלום {{1}}, שדרגנו את המערכת והחשבון {{2}} פעיל כרגיל. אין צורך לעשות דבר.", "he")
        self.assert_clean("שלום {{1}}, החיוב בסך {{2}} בכרטיס קרדיט המסתיים בספרות {{3}} בוצע. הקבלה מצורפת.", "he")
        self.assert_clean("שלום {{1}}, זיכוי כספי בסך {{2}} הועבר לכרטיס שלך. הסכום יופיע תוך 5 ימי עסקים.", "he")

    def test_offers_hidden_in_variables_samples_and_links(self):
        def where(report, code):
            return {f["where"] for f in report.findings if f["code"] == code}

        meta_example = {"language": "en_US", "parameter_format": "named", "components": [{
            "type": "BODY", "text": "Hi {{first_name}}, we apologize for the delay in your order {{order_id}}. "
                                    "We have deposited a {{credit}} to your account. Thank you for your patience.",
            "example": {"body_text_named_params": [{"param_name": "first_name", "example": "Noa"},
                                                   {"param_name": "order_id", "example": "ORD-48213"},
                                                   {"param_name": "credit", "example": "$5 credit"}]}}]}
        report = check(meta_example)
        self.assertIn("body variable {{credit}}", where(report, "wording_credit"))
        self.assertIn("apology_compensation", codes(report, "warning"))
        sample = check({"language": "en_US", "body": {"text": "Hi {{1}}, order {{2}} is confirmed. Note: {{3}} applies.",
                                                      "examples": ["Noa", "ORD-48213", "20% off your next order"]}})
        self.assertIn("body variable {{3}}", where(sample, "wording_offer"))
        link = check_text(PLAIN, buttons=[{"type": "URL", "text": "View order", "url": "https://example.com/deals/{{1}}",
                                           "example": "https://example.com/deals/ORD-48213"}])
        self.assertIn("button 1 (URL 'View order') link", where(link, "wording_offer"))

    def test_apology_with_compensation_but_not_with_a_refund(self):
        for body, language in [
            ("Sorry for the delay with order {{1}}. We've added $5 to your credit balance. Thanks.", "en_US"),
            ("Sorry for the delay with order {{1}}. Here is a $5 gift card as a thank you for your patience.", "en_US"),
            ("Sorry for the delay with order {{1}}. We've credited $5 to your account.", "en_US"),
            ("שלום {{1}}, מתנצלים על העיכוב. קיבלת זיכוי לקנייה הבאה בכרטיס המועדון.", "he"),
            ("שלום {{1}}, מתנצלים על העיכוב בהזמנה {{2}}. זיכינו את חשבונך ב-20 ₪.", "he"),
        ]:
            self.assert_flagged(body, "apology_compensation", language)
        self.assert_clean("Sorry, order {{1}} was cancelled. The amount was credited back to your card.")
        self.assert_clean("שלום {{1}}, מתנצלים, ההזמנה {{2}} בוטלה. זיכינו את כרטיס האשראי שלך בסכום המלא.", "he")

    def test_safety_advice_is_not_a_request_for_a_code(self):
        for body, language in [
            ("Hi {{1}}, a new device signed in to account {{2}}. Never share your PIN or one-time code with anyone.",
             "en_US"),
            ("Hi {{1}}, your password was changed. No one from {{2}} will ever ask for your verification code.",
             "en_US"),
            ("שלום {{1}}, בוצעה כניסה לחשבון {{2}} ממכשיר חדש. אין למסור את קוד האימות לאף אחד.", "he"),
        ]:
            report = check_text(body, language=language)
            self.assertEqual(problems(report), [], body)
            self.assertIn("safety_advice", codes(report, "info"))
        self.assert_flagged("Hi {{1}}, do not share it with anyone: your verification code is {{2}}.", "wording_otp")
        self.assert_flagged("Hi {{1}}, never share your one-time code {{2}} with anyone.", "wording_otp")
        self.assert_flagged("Hi {{1}}, please reply with your credit card number to confirm order {{2}}.",
                            "wording_sensitive")

    def test_feedback_must_be_specific(self):
        self.assert_flagged("Hi {{1}}, how are we doing? Rate us below. Thanks.", "generic_feedback")
        report = check_text("Hi {{1}}, how was the delivery of order {{2}} on {{3}}? Tap a button below to rate it.")
        self.assertNotIn("generic_feedback", codes(report))


class Hygiene(unittest.TestCase):
    def test_language_checks(self):
        hebrew = "שלום {{1}}, ההזמנה {{2}} התקבלה ואושרה. נעדכן כשהיא תצא למשלוח."
        self.assertIn("language_code", codes(check_text(hebrew, language="iw"), "warning"))
        self.assertIn("language_mismatch", codes(check_text(hebrew, language="en_US"), "warning"))
        self.assertEqual(problems(check_text(hebrew, language="he")), [])

    def test_hidden_direction_marks_and_link_shorteners(self):
        self.assertIn("bidi_controls", codes(check_text(
            "שלום {{1}}, ההזמנה \u202b{{2}}\u202c התקבלה. תודה רבה.", language="he"), "warning"))
        self.assertIn("url_shortener", codes(check_text(
            "Hi {{1}}, track order {{2}} at bit.ly/abc123 any time. Thanks."), "warning"))

    def test_length_limits(self):
        self.assertIn("body_length", codes(check_text("Hi {{1}}, " + "x" * 1100 + " end."), "error"))
        self.assertIn("body_length_soft", codes(check_text("Hi {{1}}, " + "word " * 120 + "end."), "warning"))


class CommandLine(unittest.TestCase):
    def run_cli(self, *args, stdin=None):
        return subprocess.run([sys.executable, "-B", SCRIPT] + list(args), input=stdin,
                              capture_output=True, text=True, encoding="utf-8")

    def test_exit_codes(self):
        ok = self.run_cli("--text", PLAIN, "--language", "en_US", "--sample", "Noa", "--sample", "ORD-48213")
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertIn("Result: PASS", ok.stdout)
        self.assertEqual(self.run_cli("--text", "{{1}}, your order is confirmed.").returncode, 1)
        self.assertEqual(self.run_cli("-", stdin="not json").returncode, 2)
        self.assertEqual(self.run_cli("-", stdin="").returncode, 2)
        self.assertEqual(self.run_cli().returncode, 2)

    def test_json_file_and_json_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "template.json")
            with open(path, "w", encoding="utf-8") as handle:
                json.dump(GOOD_HE, handle, ensure_ascii=False)
            result = self.run_cli(path, "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        parsed = json.loads(result.stdout)
        self.assertIn("order_shipped_he", json.dumps(parsed, ensure_ascii=False))

    def test_meta_list_response_and_malformed_samples(self):
        listing = {"data": [dict(GOOD_EN, name="listed_one"), dict(GOOD_HE, name="listed_two")], "paging": {}}
        result = self.run_cli("-", stdin=json.dumps(listing, ensure_ascii=False))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("listed_one", result.stdout)
        self.assertIn("listed_two", result.stdout)
        bad = {"language": "en_US", "components": [{"type": "BODY", "text": PLAIN, "example": {"body_text": 5}}]}
        result = self.run_cli("-", stdin=json.dumps(bad))
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("Traceback", result.stderr)


def _read(*parts):
    with open(os.path.join(SKILL, *parts), encoding="utf-8") as handle:
        return handle.read()


def _sections(markdown):
    found = {}
    for match in re.finditer(r"^## (\d+)\.[^\n]*\n(.*?)(?=^## |\Z)", markdown, re.S | re.M):
        found[match.group(1)] = match.group(2)
    return found


def _table_rows(section):
    rows = []
    for line in section.splitlines():
        if line.startswith("|") and not re.match(r"^\|[\s\-|]+\|$", line):
            rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
    return rows[1:]


def _code(cell):
    spans = re.findall(r"`([^`]*)`", cell)
    return spans[0] if spans else None


def _language(text):
    return "he" if re.search(r"[\u0590-\u05FF]", text) else "en_US"


def _buttons(cell):
    if cell.startswith("URL:"):
        return [{"type": "URL", "text": cell[4:].strip(), "url": "https://example.com/r/{{1}}",
                 "example": "https://example.com/r/ORD-48213"}], None
    if cell.startswith("Quick reply:"):
        return [{"type": "QUICK_REPLY", "text": t.strip()} for t in cell[len("Quick reply:"):].split("·")], None
    if cell.startswith("Document header"):
        return [], {"format": "DOCUMENT"}
    return [], None


class DocumentedExamples(unittest.TestCase):
    """The examples shipped with the skill must pass the validator they recommend."""

    def test_examples_tables(self):
        sections = _sections(_read("references", "examples.md"))
        for number in ("1", "2", "3"):
            for row in _table_rows(sections[number]):
                body, samples = _code(row[1]), [s.strip() for s in row[2].split("·")]
                buttons, header = _buttons(row[3])
                data = {"language": _language(body),
                        "body": {"text": body, "examples": samples}, "buttons": buttons}
                if header:
                    data["header"] = header
                with self.subTest(section=number, use_case=row[0]):
                    self.assertEqual(problems(check(data)), [])
        rewrites = [row for row in _table_rows(sections["4"]) if _code(row[0]) and _code(row[1])]
        self.assertGreaterEqual(len(rewrites), 10)
        for before, after, _why in rewrites:
            before, after = _code(before), _code(after)
            with self.subTest(after=after[:40]):
                self.assertTrue(problems(check_text(before, language=_language(before))), "before should be flagged")
                self.assertEqual(problems(check_text(after, language=_language(after))), [])

    def test_json_payloads_in_docs(self):
        blocks = re.findall(r"```json\n(.*?)```", _read("references", "output-format.md"), re.S)
        blocks += re.findall(r"```json\n(.*?)```", _read("SKILL.md"), re.S)
        self.assertGreaterEqual(len(blocks), 4)
        for block in blocks:
            with self.subTest(block=block[:60]):
                self.assertEqual(problems(check(json.loads(block))), [])


if __name__ == "__main__":
    unittest.main()
