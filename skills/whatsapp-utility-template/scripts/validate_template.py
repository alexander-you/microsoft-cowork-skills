#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical pre-submission checks for WhatsApp templates aimed at Meta's Utility category.

Part of the "whatsapp-utility-template" Copilot Cowork skill.

* Standard library only. No network access. Never sends or submits anything.
* Checks structure (lengths, variables, samples, buttons, language) against Meta's
  published rules and flags wording that often pushes a template into Marketing.
* It cannot predict Meta's decision. Category is a judgment call, and Meta decides.

Usage:
    python3 validate_template.py template.json
    python3 validate_template.py - < template.json
    python3 validate_template.py --text "Hi {{1}}, your order {{2}} has shipped. Tap below to track it." --language en_US
    python3 validate_template.py template.json --format json

Input: a Cloud API template-creation payload ({"name", "language", "category",
"components": [...]}), a simpler object ({"body": ..., "header": ..., "footer": ...,
"buttons": [...]}), a JSON list of either, or Meta's template list response ({"data": [...]}).

Exit codes: 0 = no errors, 1 = errors found, 2 = input could not be read or checked.

Rules last verified against Meta's documentation on 22 December 2026.
Provided as-is, without warranty of any kind (MIT License). Not affiliated with Meta.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from urllib.parse import unquote

VERSION = "1.0.0"
RULES_VERIFIED = "2026-12-22"

# Limits from Meta's template components and overview pages.
MAX_NAME = 512
MAX_HEADER = 60
MAX_BODY = 1024
SOFT_BODY = 550  # vendor-reported cap on some stacks; Meta's component limit is 1,024
MAX_FOOTER = 60
MAX_BUTTONS = 10
MAX_BY_TYPE = {"QUICK_REPLY": 10, "URL": 2, "PHONE_NUMBER": 1, "COPY_CODE": 1}
MAX_BUTTON_LABEL = 40
SOFT_BUTTON_LABEL = 25
MAX_URL = 2000
MAX_COPY_CODE = 20
MAX_EMOJIS = 10  # vendor-reported

SUPPORTED_LANGUAGES = frozenset(
    """
    af sq ar ar_EG ar_AE ar_LB ar_MA ar_QA az be_BY bn bn_IN bg ca zh_CN zh_HK zh_TW hr cs da
    prs_AF nl nl_BE en en_GB en_US en_AE en_AU en_CA en_GH en_IE en_IN en_JM en_MY en_NZ en_QA
    en_SG en_UG en_ZA et fil fi fr fr_BE fr_CA fr_CH fr_CI fr_MA ka de de_AT de_CH el gu ha he
    hi hu id ga it ja kn kk rw_RW ko ky_KG lo lv lt mk ms ml mr nb ps_AF fa pl pt_BR pt_PT pa
    ro ru sr si_LK sk sl es es_AR es_CL es_CO es_CR es_DO es_EC es_HN es_MX es_PA es_PE es_ES
    es_UY sw sv ta te th tr uk ur uz vi zu
    """.split()
)
ARABIC_SCRIPT_LANGS = {"ar", "fa", "ur", "ps", "prs"}

CATEGORIES = {"UTILITY", "MARKETING", "AUTHENTICATION"}
MEDIA_HEADER_FORMATS = {"IMAGE", "VIDEO", "DOCUMENT", "LOCATION"}

TOKEN_RE = re.compile(r"\{\{([^{}]*)\}\}")
POSITIONAL_RE = re.compile(r"^[1-9][0-9]*$")
NAMED_RE = re.compile(r"^[a-z_]+$")
NAMED_WITH_DIGITS_RE = re.compile(r"^[a-z_][a-z0-9_]*$")
NAME_RE = re.compile(r"^[a-z0-9_]+$")
URL_RE = re.compile(r"https?://[^\s<>\"']+|www\.[^\s<>\"']+", re.I)
HEBREW_LETTER = "\u05D0-\u05EA"

SHORTENER_DOMAINS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly", "rebrand.ly",
    "cutt.ly", "shorturl.at", "tiny.cc", "rb.gy", "t.ly", "s.id", "lnkd.in", "bl.ink",
    "short.io", "wa.link", "shorte.st", "adf.ly", "v.gd", "qr.ae", "tr.ee",
}
BARE_SHORTENER_RE = re.compile(
    r"(?<![\w.@/])(?:" + "|".join(re.escape(d) for d in sorted(SHORTENER_DOMAINS)) + r")/[^\s<>\"']*", re.I)

BIDI_CONTROLS = {
    "\u200E": "LEFT-TO-RIGHT MARK", "\u200F": "RIGHT-TO-LEFT MARK", "\u061C": "ARABIC LETTER MARK",
    "\u202A": "LRE", "\u202B": "RLE", "\u202C": "PDF", "\u202D": "LRO", "\u202E": "RLO",
    "\u2066": "LRI", "\u2067": "RLI", "\u2068": "FSI", "\u2069": "PDI",
}
INVISIBLES = {"\u200B": "ZERO WIDTH SPACE", "\uFEFF": "BYTE ORDER MARK", "\u2060": "WORD JOINER"}

PROMO_EMOJIS = set(
    "\U0001F389\U0001F38A\U0001F381\U0001F525\U0001F4A5\U0001F6CD\U0001F4B8\U0001F911\U0001F4B0"
    "\U0001F3F7\U0001F4AF\u23F0\U0001F6A8\U0001F973\U0001F193\U0001F195\u26A1\u2728\U0001F31F"
    "\u2B50\U0001F60D\U0001F6D2\U0001F48E\U0001F3C6\U0001F4E3\U0001F4E2\U0001F3AF\U0001F4B2"
)

CAPS_ALLOWLIST = {
    "COVID", "HTTP", "HTTPS", "IBAN", "SWIFT", "VISA", "NASA", "NATO", "UTC", "GMT", "OTP",
    "ATM", "PIN", "SMS", "URL", "USD", "EUR", "GBP", "ILS", "NIS", "VAT", "FAQ", "PDF", "IATA",
    "UPS", "DHL", "FEDEX", "USPS", "EMS", "API", "WABA", "CVV", "IVR", "ETA", "BSP",
}

WEAK_SAMPLES = {
    "test", "testing", "sample", "example", "value", "variable", "var", "param", "parameter",
    "x", "xx", "xxx", "xxxx", "abc", "123", "1234", "12345", "0", "1", "name", "foo", "bar",
    "lorem", "ipsum", "n/a", "na", "tbd", "placeholder", "text", "string", "dummy", "aaa",
    "בדיקה", "טסט", "דוגמה", "דוגמא", "שם", "ערך", "משתנה",
}

# A refund to the payment card or bank account is money owed, not store credit. A club, gift or
# loyalty card is store credit, so it is not excluded.
EN_REFUND = (r"credit(?:ed|s)?(?=[^.!?\n]{0,60}?(?<!\w)(?:to|on|onto|back to) (?:your|the) (?:original |same )?"
             r"(?:payment method|card|credit card|debit card|bank account|account ending)(?!\w))")
HE_REFUND = (r"(?<![\u05D0-\u05EA])[והבכלמש]{0,3}(?:זיכוי|זיכינו)(?= כספי|[^.!?\n]{0,60}?(?<![\u05D0-\u05EA])(?:ל|ב)?ה?"
             r"(?:כרטיס(?:ים)?(?! ה?(?:מועדון|מתנה|הטבות|הטבה|חבר|נאמנות|לקוח|גיפט))|חשבון הבנק|"
             r"אמצעי התשלום))")

# Phrases removed before the wording scan, because they are functional, not promotional.
EN_EXCLUDE = [
    r"toll[- ]free", r"hands[- ]free", r"feel free", r"free of charge", r"free cancellation",
    r"free of (?:any )?(?:errors|defects)", r"(?:sugar|gluten|lactose|alcohol)[- ]free",
    r"point of sale", r"bill of sale", r"sales? (?:tax|receipt|invoice|order)", r"deal(?:t|s)? with",
    r"credit card", r"credit (?:limit|score|report|line|note|union|check)", r"line of credit", EN_REFUND,
    r"system upgrade", r"scheduled upgrade",
    r"upgrade (?:of|to) (?:our|the) (?:system|systems|app|platform|network|servers?)",
    r"(?:cannot|can't|can not|unable to|no longer|could not|couldn't) offer", r"exclusive of",
    r"gift (?:card|order|wrap(?:ping)?|receipt|message)",
]
HE_EXCLUDE = [
    r"בהנחה ש(?!ל)",
    r"(?:אנו |אנחנו )?מבצע(?:ים|ת)? (?:עבודות|תחזוקה|עדכון|שדרוג|בדיקה|בדיקות)",
    r"שדרוג (?:מערכות|מערכת|תשתית|תשתיות|תוכנה|גרסה|גרסת|האפליקציה|האתר)",
    r"בהזדמנות (?:הראשונה|הקרובה|זו)",
    r"כרטיס(?:י)? (?:ה)?קרדיט",
    HE_REFUND,
]
# The apology-plus-compensation check keeps gift cards and credit balances in view.
COMPENSATION_EXCLUDE = [r"credit card", r"credit (?:limit|score|report|line|union|check)", r"line of credit",
                        EN_REFUND, r"בהנחה ש(?!ל)", r"כרטיס(?:י)? (?:ה)?קרדיט", HE_REFUND]

# Safety advice ("never share your code", "אין למסור את הקוד") is not a request for a secret. The negated
# clause runs to the end of the sentence; if a variable follows in that sentence ("do not share it: your
# code is {{1}}"), the clause may be delivering a code, so it is not treated as advice.
_NEG_TAIL = r"[^.!?\n{]{0,80}(?![^.!?\n]*\{\{)"
_NEG_GAP = r"(?:[^.!?\n{]|\{\{[^{}\n]*\}\}){0,40}?"
NEGATED_EN = [
    r"(?:never|do not|don't|dont|must not|mustn't|should not|shouldn't)\s+(?:ever\s+)?(?:share|send|give|tell|"
    r"disclose|reveal|provide|forward|text|type|enter|reply with|read out)" + _NEG_TAIL,
    r"(?:won't|will not|would not|never|do not|don't|does not|doesn't)\s+(?:ever\s+)?(?:ask|request|call|text|"
    r"email|message|contact)" + _NEG_TAIL,
    r"(?:no one|nobody|no employee|no representative)" + _NEG_GAP + r"(?<!\w)(?:ask|request)" + _NEG_TAIL,
]
NEGATED_HE = [
    r"לעולם (?:לא|אל)\s+[^\s{]+" + _NEG_TAIL,
    r"(?:אין|אל)\s+(?:למסור|לשלוח|לשתף|להעביר|לגלות|להקליד|להזין|תמסרו|תמסור|תמסרי|תשלחו|תשלח|תשלחי|תשתפו|"
    r"תשתף|תשתפי|תעבירו|תעביר|תעבירי|תגלו|תגלה|תגלי|תקלידו|תקליד|תזינו|תזין)" + _NEG_TAIL,
    r"(?:לא|אף פעם לא)\s+(?:נבקש|נשאל|נפנה|מבקשים|מבקשת|מבקש|יבקש|יבקשו)" + _NEG_TAIL,
    r"אף (?:אחד|נציג|עובד)" + _NEG_GAP + r"(?:יבקש|יבקשו|יפנה)" + _NEG_TAIL,
]

APOLOGY_EN = [r"sorry", r"apologi[sz](?:e|es|ed|ing)", r"apolog(?:y|ies)", r"regret", r"inconvenience",
              r"thanks? (?:you )?for (?:your|the) patience", r"make up for", r"make (?:it|this|things) right"]
APOLOGY_HE = [r"מתנצל(?:ים|ת|ות)?", r"מצטער(?:ים|ת|ות)?", r"סליחה", r"התנצלות(?:נו)?", r"אי[- ]ה?נוחות",
              r"תודה על ה?סבלנות(?:כם|ך)?", r"לפצות(?:כם|ך)?"]
COMPENSATION_EN = [r"credit(?:ed|s)?", r"gift ?cards?(?! (?:order|balance|number|purchase))", r"vouchers?",
                   r"coupons?", r"discounts?", r"promo(?:tion(?:al)?)? ?codes?", r"\d+\s?%\s?off", r"cash ?back",
                   r"(?:bonus|reward|loyalty) points", r"\d[\d,]* points", r"compensation", r"goodwill",
                   r"(?:for|on|towards?|off) (?:your|the) next (?:order|purchase)"]
COMPENSATION_HE = [r"זיכוי", r"זיכינו", r"פיצוי", r"פיצינו", r"קרדיט", r"שובר(?:ים)?", r"קופון(?:ים)?", r"הנחה",
                   r"הנחות", r"כרטיס(?:י)? ה?מתנה", r"גיפט ?קארד", r"תו(?:י)? ה?(?:קנייה|קניה)", r"הטבה", r"הטבות",
                   r"\d[\d,]* נקודות", r"נקודות ה?(?:מועדון|זכות|בונוס|הטבה)",
                   r"(?:ל|ב)(?:קנייה|קניה|רכישה) הבאה", r"להזמנה הבאה"]

_EN_ASK = (r"(?:send|share|reply with|provide|enter|type|confirm|give us|tell us|text us|submit|verify)"
           r"(?:\W+\w+){0,4}?\W+")
_EN_SECRET = (r"(?:full |complete |whole )?(?:credit card number|card number|account number|bank account|"
              r"passport number|social security number|ssn|national id(?: number)?|id number|cvv|cvc|"
              r"security code|password|pin(?: code)?|one[- ]time (?:password|passcode|code)|otp)")
_HE_ASK = (r"(?:שלחו|שלח|שלחי|השיבו|השב|השיבי|הקלידו|הקלד|הקלידי|הזינו|הזן|הזיני|מסרו|מסור|מסרי|ספקו|"
           r"אשרו|אמתו|כתבו|רשמו|לשלוח|להזין|להקליד|למסור|לאמת)(?:\s+\S+){0,4}?\s+")
_HE_SECRET = (r"(?:מספר (?:ה)?כרטיס(?: (?:ה)?אשראי)?|מספר (?:ה)?חשבון|(?:מספר )?תעודת (?:ה)?זהות|מספר זהות|"
              r"סיסמ(?:ה|א|תך|תכם)|קוד (?:ה)?(?:אימות|סודי)|(?:ה)?ספרות שבגב הכרטיס)")

# (key, basis, label, note, English patterns, Hebrew patterns)
SIGNAL_GROUPS = [
    ("offer", "Meta", "Offer, discount or incentive wording",
     "Offers make the whole template Marketing, even when the rest is transactional (mixed content).",
     [r"discounts?", r"discounted", r"\d+\s?%\s?off", r"offers?", r"deals?", r"sales?", r"promo(?:tion)?s?",
      r"promo ?codes?", r"coupons?", r"vouchers?", r"cash ?back", r"save (?:up to |over |an extra )?[$€£₪]?\d+",
      r"save (?:big|more|money|now|on)", r"savings", r"special (?:price|offer|deal)", r"bonus", r"rewards?",
      r"loyalty points", r"(?:for|on|towards?|off) (?:your|the) next (?:order|purchase)"],
     [r"מבצע(?:ים)?", r"סייל", r"הנחה", r"הנחות", r"קופון(?:ים)?", r"קוד הנחה", r"קוד קופון", r"הטבה",
      r"הטבות", r"מחיר מיוחד", r"בונוס", r"קאשבק", r"שובר(?:ים)?", r"תו(?:י)? ה?(?:קנייה|קניה)",
      r"(?:ל|ב)(?:קנייה|קניה|רכישה) הבאה", r"להזמנה הבאה"]),
    ("free_gift", "Vendor", "'Free' or gift wording",
     "Reads as an offer in a commercial message. Meta's own essential examples use 'free' (a free vaccine), so context decides.",
     [r"free", r"gifts?", r"complimentary"],
     [r"חינם", r"מתנה", r"מתנות"]),
    ("urgency", "Vendor", "Urgency or exclusivity wording",
     "Urgency and exclusivity signal persuasion, which is Marketing.",
     [r"limited[- ]time", r"today only", r"hurry", r"don'?t miss (?:out|this (?:deal|offer|sale|chance)|our)",
      r"last chance", r"while (?:stocks?|supplies) lasts?", r"act now", r"exclusive(?:ly)?", r"only \d+ left",
      r"selling (?:fast|out)", r"before (?:it|they|stock|supplies) (?:sells?|runs?) out"],
     [r"בלעדי(?:ת|ים|ות)?", r"רק היום", r"לזמן מוגבל", r"מוגבל בזמן", r"עד (?:ל)?גמר המלאי", r"מהרו",
      r"אל תפספס(?:ו|י)?", r"אל תחמיצו", r"הזדמנות(?: אחרונה)?", r"לפני שייגמר(?:ו)? המלאי",
      r"לפני שהמלאי (?:ייגמר|נגמר)"]),
    ("sales_cta", "Vendor", "Persuasive call to action",
     "A sales call to action, including in a button, makes the template Marketing. Use functional actions (Track, Pay, Confirm, Reschedule).",
     [r"shop (?:now|our|the (?:sale|collection|look|range)|again|more|online)", r"buy (?:now|again|more|one)",
      r"order now", r"book now", r"explore", r"try (?:it )?now", r"get started",
      r"discover (?:our|more|the new|new|what'?s new|all)", r"check out (?:our|the new|what'?s new)",
      r"see what'?s new", r"grab (?:yours|it|your|them)", r"claim (?:your|now|it|yours|the offer)",
      r"redeem(?: (?:your|now|it|points))?", r"unlock (?:exclusive|special|your (?:rewards?|discounts?|offers?))",
      r"subscribe now", r"sign up now"],
     [r"קנו(?: עכשיו)?", r"גלו(?: עוד)?", r"הזמינו עכשיו", r"הצטרפו (?:עכשיו|למועדון|אלינו)",
      r"להצטרפות (?:למועדון|לתוכנית|עכשיו)", r"בואו לבקר"]),
    ("learn_more", "Vendor", "'Learn more' style call to action",
     "Meta's own privacy-update example uses 'learn more', but as a sales prompt it is Marketing. Prefer a specific, functional action.",
     [r"learn more", r"find out more", r"read more"],
     [r"למידע נוסף", r"לפרטים נוספים", r"קראו עוד"]),
    ("upsell", "Meta", "Upsell, cross-sell or product promotion",
     "Order and account messages must not promote, recommend, upsell or cross-sell.",
     [r"upgrade[sd]?", r"recommended for you", r"you (?:may|might) (?:also )?(?:like|love|enjoy)",
      r"customers also bought", r"complete the look", r"new arrivals?",
      r"(?:new|latest|festive|holiday|seasonal|summer|winter|spring|autumn|fall) collections?",
      r"just (?:landed|dropped|launched)", r"add[- ]ons?"],
     [r"שדרוג", r"שדרגו", r"שדרג", r"מומלץ לך", r"מומלצים עבורך", r"אולי יעניין אותך", r"יעניין אותך",
      r"מוצרים נוספים", r"עוד מוצרים", r"קולקציה(?: חדשה)?", r"השקה", r"חדש!", r"מוצר(?:ים)? חדש(?:ים)?"]),
    ("reengagement", "Meta", "Re-engagement or retargeting wording",
     "Retargeting (carts, 'we miss you', 'pick up where you left off') is Marketing, even if the user asked for it.",
     [r"we miss(?:ed)? you", r"come back", r"(?:in|left in) your (?:cart|basket)", r"your (?:cart|basket)",
      r"abandoned", r"when you'?re ready", r"pick up where you left off", r"still (?:interested|thinking)",
      r"complete your (?:purchase|checkout)", r"finish (?:your )?checkout"],
     [r"התגעגענו", r"מתגעגעים", r"מזמן לא ראינו", r"העגלה שלך", r"בעגלה", r"סל הקניות", r"השארת מוצרים",
      r"השלימו את הרכישה", r"נשמח לראות(?:ך| אותך) שוב"]),
    ("renewal", "Meta", "Renewal push",
     "Attempting to secure a renewal is Marketing. A neutral 'your plan ends on {{date}}' notice can be Utility.",
     [r"renew (?:now|today)", r"renew to save", r"don'?t lose (?:your|access)", r"keep (?:saving|enjoying)"],
     [r"חדשו(?: עכשיו)?", r"חדש עכשיו", r"חידוש (?:המנוי )?בהנחה", r"אל תאבדו"]),
    ("greeting", "Meta", "Greeting or relationship-building content",
     "Greetings with no transaction are relationship-building (Marketing). 'Congratulations!' on its own is unclear content.",
     [r"congratulations", r"happy (?:birthday|holidays?|new year|anniversary)", r"season'?s greetings"],
     [r"מזל טוב", r"חג שמח", r"שנה טובה", r"יום הולדת שמח"]),
    ("credit", "Meta", "Credit or compensation wording",
     "An apology plus a credit or coupon is Marketing (Meta's own example). A refund of money owed is Utility.",
     [r"credit", r"compensation", r"goodwill"],
     [r"זיכוי", r"פיצוי", r"קרדיט"]),
    ("marketing_optout", "Analysis", "Opt-out-of-promotions wording",
     "A 'stop promotions' option suggests the template is a marketing message.",
     [r"stop promo(?:tion)?s", r"unsubscribe from (?:promotions|marketing|offers)"],
     [r"הסרה מדיוור", r"להסרה מדיוור", r"הסרה מרשימת (?:ה)?תפוצה"]),
    ("advert_marker", "Analysis", "Advertisement marker",
     "If Israeli law requires the word 'פרסומת', the message is an advertisement, which is Marketing.",
     [r"advertisement"],
     [r"פרסומת"]),
    ("otp", "Meta", "One-time passcode content",
     "One-time passcodes must use an Authentication template. Since 1 Dec 2026 a template that should be Authentication is rejected.",
     [r"one[- ]time (?:password|passcode|code|pin)", r"otp", r"verification code", r"login code", r"passcode"],
     [r"קוד (?:ה)?אימות", r"קוד (?:ה)?חד[- ]פעמי", r"(?:ה)?סיסמה (?:ה)?חד[- ]פעמית", r"קוד (?:ה)?התחברות",
      r"קוד (?:ה)?כניסה לחשבון"]),
    ("sensitive", "Meta", "Request for a sensitive identifier",
     "Never ask users to send full card, account or ID numbers, passwords or codes. Referring to the last 4 digits is fine.",
     [_EN_ASK + _EN_SECRET],
     [_HE_ASK + _HE_SECRET]),
    ("threat", "Meta", "Threatening wording",
     "Threats (for example legal action) are a rejection reason. State facts and deadlines neutrally.",
     [r"legal action", r"lawsuit", r"debt collection agency", r"collections? agency"],
     [r"הליכים משפטיים", r"צעדים משפטיים", r"תביעה משפטית", r"נגיש תביעה", r"הוצאה לפועל", r"לטיפול משפטי",
      r"גבייה משפטית"]),
]

# Sales words that are too ambiguous in running text but a clear signal as a button label.
BUTTON_ONLY_EN = [r"shop", r"buy", r"store", r"catalog(?:ue)?", r"purchase"]
BUTTON_ONLY_HE = [r"לחנות", r"לרכישה", r"רכישה", r"לקנייה", r"קנייה", r"לקטלוג", r"קטלוג"]

HE_GENDERED = [r"לחץ", r"הקש", r"היכנס", r"עקוב", r"התקשר", r"הירשם", r"תוכל", r"תרצה", r"הורד"]

# Feedback requests are Utility only when they name a specific order or interaction (Meta).
FEEDBACK_EN = [r"how are we doing", r"how did we do", r"rate us", r"review us", r"rate your experience",
               r"tell us (?:about |how )?(?:your experience|what you think|how we did)",
               r"share your (?:feedback|experience|thoughts|opinion)", r"leave (?:us )?a review",
               r"write (?:us )?a review", r"(?:take|complete|fill (?:in|out)) (?:our|a|this|the) "
               r"(?:short |quick |brief )?survey", r"we'?d love (?:to hear|your feedback)",
               r"give us (?:your )?feedback", r"your (?:feedback|opinion) matters"]
FEEDBACK_HE = [r"איך היה", r"איך הייתה", r"מה דעתך", r"מה דעתכם", r"נשמח לשמוע", r"(?<!ש)דרגו", r"לדרג",
               r"ספרו לנו", r"השאירו (?:לנו )?(?:ביקורת|חוות דעת)", r"חוות דעת", r"סקר(?:ים)?", r"שביעות רצון",
               r"משוב"]


def _compile_terms(en, he):
    he_prefix = "(?<![" + HEBREW_LETTER + "])(?:[והבכלמש]{0,3})"
    he_suffix = "(?![" + HEBREW_LETTER + "])"
    en_re = re.compile(r"(?<!\w)(?:" + "|".join(en) + r")(?!\w)", re.I) if en else None
    he_re = re.compile(he_prefix + "(?:" + "|".join(he) + ")" + he_suffix) if he else None
    return en_re, he_re


def _compile_groups():
    compiled = []
    for key, basis, label, note, en, he in SIGNAL_GROUPS:
        en_re, he_re = _compile_terms(en, he)
        compiled.append((key, basis, label, note, en_re, he_re))
    return compiled


COMPILED_GROUPS = _compile_groups()
FEEDBACK_RES = _compile_terms(FEEDBACK_EN, FEEDBACK_HE)
APOLOGY_RES = _compile_terms(APOLOGY_EN, APOLOGY_HE)
COMPENSATION_RES = _compile_terms(COMPENSATION_EN, COMPENSATION_HE)
EN_EXCLUDE_RE = re.compile("|".join(EN_EXCLUDE), re.I)
HE_EXCLUDE_RE = re.compile("|".join(HE_EXCLUDE))
COMPENSATION_EXCLUDE_RE = re.compile("|".join(COMPENSATION_EXCLUDE), re.I)
NEGATED_RE = re.compile(r"(?<!\w)(?:" + "|".join(NEGATED_EN) + r")|(?<![" + HEBREW_LETTER + "])[וש]?(?:"
                        + "|".join(NEGATED_HE) + ")", re.I)
# Groups where safety advice ("never share your code") must not count as a hit.
NEGATION_AWARE = ("otp", "sensitive")
BUTTON_ONLY_RE = re.compile(
    r"(?<!\w)(?:" + "|".join(BUTTON_ONLY_EN) + r")(?!\w)|(?<![" + HEBREW_LETTER + "])(?:"
    + "|".join(BUTTON_ONLY_HE) + ")(?![" + HEBREW_LETTER + "])", re.I)
NIQQUD_RE = re.compile("[\u0591-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]")
HE_GENDERED_RE = re.compile(
    "(?<![" + HEBREW_LETTER + "])(?:" + "|".join(HE_GENDERED) + ")(?![" + HEBREW_LETTER + "])"
)
HE_SLASH_RE = re.compile("[" + HEBREW_LETTER + "]+/(?:י|ה|ת|ים|ות)(?![" + HEBREW_LETTER + "])")


class TemplateError(ValueError):
    """Raised when the input cannot be interpreted as a template."""


# --------------------------------------------------------------------------- input


def _text_of(value):
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        for key in ("text", "body", "value"):
            if isinstance(value.get(key), str):
                return value[key]
    raise TemplateError("Expected text but got %r" % (value,))


def _samples_from(obj, *keys):
    """Return (samples, provided). Samples are a list (positional) or a dict (named)."""
    if not isinstance(obj, dict):
        return None, False
    for key in keys:
        if key not in obj or obj[key] is None:
            continue
        value = obj[key]
        if isinstance(value, dict):
            if "body_text" in value or "header_text" in value:
                field = "body_text" if "body_text" in value else "header_text"
                inner = value[field]
                if inner is None:
                    return None, False
                if isinstance(inner, str):
                    inner = [inner]
                if not isinstance(inner, list):
                    raise TemplateError("'%s' must be a list of sample values, for example [[\"Noa\", \"ORD-1\"]]."
                                        % field)
                if inner and isinstance(inner[0], list):
                    inner = inner[0]
                return [str(v) for v in inner], True
            for named_key in ("body_text_named_params", "header_text_named_params"):
                if named_key in value:
                    params = value[named_key]
                    if not isinstance(params, list) or not all(isinstance(p, dict) for p in params):
                        raise TemplateError("%s must be a list of {param_name, example} objects." % named_key)
                    return {str(p.get("param_name")): str(p.get("example", "")) for p in params}, True
            return {str(k): str(v) for k, v in value.items()}, True
        if isinstance(value, list):
            if value and all(isinstance(p, dict) and "param_name" in p for p in value):
                return {str(p["param_name"]): str(p.get("example", "")) for p in value}, True
            if value and isinstance(value[0], list):
                value = value[0]
            return [str(v) for v in value], True
        return [str(value)], True
    return None, False


def _as_list(value, what):
    if value is None:
        return []
    if not isinstance(value, list):
        raise TemplateError("'%s' must be a list." % what)
    return value


def _normalize_button(raw):
    if not isinstance(raw, dict):
        raise TemplateError("Each button must be an object, got %r" % (raw,))
    kind = str(raw.get("type", "")).strip().upper().replace(" ", "_").replace("-", "_")
    aliases = {
        "QR": "QUICK_REPLY", "REPLY": "QUICK_REPLY", "LINK": "URL", "WEBSITE": "URL", "VISIT_WEBSITE": "URL",
        "PHONE": "PHONE_NUMBER", "CALL": "PHONE_NUMBER", "CALL_PHONE": "PHONE_NUMBER", "COPY": "COPY_CODE",
    }
    kind = aliases.get(kind, kind)
    example = raw.get("example", raw.get("examples", raw.get("sample")))
    if isinstance(example, list):
        example = example[0] if example else None
    url = raw.get("url")
    phone = raw.get("phone_number", raw.get("phone"))
    return {
        "type": kind,
        "text": raw.get("text", raw.get("label")),
        "url": None if url is None else str(url),
        "phone_number": None if phone is None else str(phone),
        "example": None if example is None else str(example),
    }


def normalize(data, source="json"):
    """Turn a Cloud API payload or a simple object into one internal shape."""
    if not isinstance(data, dict):
        raise TemplateError("A template must be a JSON object.")
    language = data.get("language")
    if isinstance(language, dict):
        language = language.get("code")
    if language is not None and not isinstance(language, str):
        raise TemplateError("'language' must be a code such as 'he' or 'en_US'.")
    tpl = {
        "source": source,
        "name": data.get("name"),
        "language": language,
        "category": data.get("category"),
        "parameter_format": data.get("parameter_format"),
        "header": None,
        "body": None,
        "footer": None,
        "buttons": [],
    }
    if isinstance(data.get("components"), list):
        tpl["source"] = "api"
        for comp in data["components"]:
            if not isinstance(comp, dict):
                raise TemplateError("Each component must be an object, got %r" % (comp,))
            ctype = str(comp.get("type", "")).upper()
            if ctype == "HEADER":
                samples, provided = _samples_from(comp, "example")
                tpl["header"] = {"format": str(comp.get("format", "TEXT")).upper(), "text": _text_of(comp.get("text")),
                                 "samples": samples, "samples_provided": provided}
            elif ctype == "BODY":
                samples, provided = _samples_from(comp, "example")
                tpl["body"] = {"text": _text_of(comp.get("text")) or "", "samples": samples,
                               "samples_provided": provided}
            elif ctype == "FOOTER":
                tpl["footer"] = _text_of(comp.get("text")) or ""
            elif ctype == "BUTTONS":
                tpl["buttons"] = [_normalize_button(b) for b in _as_list(comp.get("buttons"), "buttons")]
        return tpl

    body = data.get("body")
    if body is not None:
        samples, provided = _samples_from(body if isinstance(body, dict) else {}, "examples", "example", "samples")
        if not provided:
            samples, provided = _samples_from(data, "body_examples", "samples", "examples")
        tpl["body"] = {"text": _text_of(body) or "", "samples": samples, "samples_provided": provided}
    header = data.get("header")
    if header is not None:
        fmt = "TEXT"
        if isinstance(header, dict):
            fmt = str(header.get("format", "TEXT")).upper()
        samples, provided = _samples_from(header if isinstance(header, dict) else {}, "examples", "example", "samples")
        if not provided:
            samples, provided = _samples_from(data, "header_examples")
        tpl["header"] = {"format": fmt, "text": _text_of(header) if fmt == "TEXT" else None,
                         "samples": samples, "samples_provided": provided}
    footer = data.get("footer")
    if footer is not None:
        tpl["footer"] = _text_of(footer) or ""
    tpl["buttons"] = [_normalize_button(b) for b in _as_list(data.get("buttons"), "buttons")]
    return tpl


# --------------------------------------------------------------------------- helpers


def _tokens(text):
    out = []
    for match in TOKEN_RE.finditer(text or ""):
        inner = match.group(1)
        if POSITIONAL_RE.match(inner):
            kind = "positional"
        elif NAMED_RE.match(inner):
            kind = "named"
        elif NAMED_WITH_DIGITS_RE.match(inner):
            kind = "named_digits"
        else:
            kind = "invalid"
        out.append((kind, inner, match.start(), match.end()))
    return out


def _strip_tokens(text):
    return TOKEN_RE.sub(" ", text or "")


def _distinct(tokens):
    keys = []
    for kind, inner, _start, _end in tokens:
        if kind != "invalid" and inner not in keys:
            keys.append(inner)
    return keys


def _sample_values(samples, keys):
    """Map variable keys to samples. A list maps to {{1}}, {{2}}... or to named variables in order of appearance."""
    if isinstance(samples, dict):
        return {str(k).strip("{} "): v for k, v in samples.items()}
    if isinstance(samples, list):
        if keys and not all(POSITIONAL_RE.match(k) for k in keys):
            return {key: samples[i] for i, key in enumerate(keys) if i < len(samples)}
        return {str(i + 1): v for i, v in enumerate(samples)}
    return {}


def _variable_texts(tokens, samples):
    """Return (key, text) per variable: the words of a named variable plus its sample value."""
    distinct = _distinct(tokens)
    values = _sample_values(samples, distinct) if distinct else {}
    out = []
    for key in distinct:
        parts = [] if POSITIONAL_RE.match(key) else [key.replace("_", " ")]
        sample = str(values.get(key) or "")
        if sample.strip():
            parts.append(sample)
        if parts:
            out.append((key, "\n".join(parts)))
    return out


def _url_words(url):
    """Turn a URL into words, so '/spring_sale/' reads as 'spring sale'."""
    return re.sub(r"[/._\-?=&#%+:~,;@!$'()*\[\]]+", " ", unquote(_strip_tokens(url or "")))


def count_emojis(text):
    count = 0
    after_zwj = False
    pending_flag = False
    for ch in text or "":
        cp = ord(ch)
        if cp == 0x200D:
            after_zwj = True
            continue
        if cp == 0xFE0F or 0x1F3FB <= cp <= 0x1F3FF:
            continue
        if 0x1F1E6 <= cp <= 0x1F1FF:
            if pending_flag:
                pending_flag = False
                continue
            pending_flag = True
            count += 1
            after_zwj = False
            continue
        pending_flag = False
        is_emoji = (0x1F000 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF or 0x2B00 <= cp <= 0x2BFF
                    or 0x231A <= cp <= 0x231B or 0x23E9 <= cp <= 0x23FA or cp in (0x3030, 0x303D, 0x3297, 0x3299))
        if is_emoji and not after_zwj:
            count += 1
        after_zwj = False
    return count


def _script_counts(text):
    clean = URL_RE.sub(" ", _strip_tokens(text))
    hebrew = sum(1 for ch in clean if "\u05D0" <= ch <= "\u05EA")
    arabic = sum(1 for ch in clean if "\u0600" <= ch <= "\u06FF")
    latin = sum(1 for ch in clean if ch.isascii() and ch.isalpha())
    return hebrew, arabic, latin


def _first_strong(text):
    for ch in _strip_tokens(text):
        direction = unicodedata.bidirectional(ch)
        if direction == "L":
            return "L"
        if direction in ("R", "AL"):
            return "R"
    return None


def _domain(url):
    match = re.match(r"^(?:https?://)?([^/?#:]+)", url.strip(), re.I)
    host = match.group(1).lower() if match else ""
    return host[4:] if host.startswith("www.") else host


def _short(text, limit=60):
    text = (text or "").replace("\n", " ")
    return text if len(text) <= limit else text[: limit - 1] + "…"


# --------------------------------------------------------------------------- report


class Report:
    def __init__(self, label):
        self.label = label
        self.findings = []
        self.stats = {}

    def add(self, severity, code, where, message, evidence=None, basis="Meta"):
        self.findings.append({"severity": severity, "code": code, "where": where, "message": message,
                              "evidence": evidence, "basis": basis})

    def count(self, severity):
        return sum(1 for f in self.findings if f["severity"] == severity)

    @property
    def result(self):
        if self.count("error"):
            return "fail"
        return "pass_with_warnings" if self.count("warning") else "pass"

    def as_dict(self):
        order = {"error": 0, "warning": 1, "info": 2}
        return {
            "template": self.label,
            "result": self.result,
            "counts": {"errors": self.count("error"), "warnings": self.count("warning"), "info": self.count("info")},
            "findings": sorted(self.findings, key=lambda f: order[f["severity"]]),
            "stats": self.stats,
        }


# --------------------------------------------------------------------------- checks


def _check_variables(report, where, text, samples, samples_provided, strict_samples, max_params=None):
    """Variable syntax, sequence and samples for one component. Returns the token list."""
    tokens = _tokens(text)
    leftovers = TOKEN_RE.sub("", text or "")
    if "{" in leftovers or "}" in leftovers:
        report.add("error", "braces", where,
                   "Unmatched or extra curly braces. Variables must look exactly like {{1}} or {{order_id}}.",
                   _short(text))
    for kind, inner, _s, _e in tokens:
        if kind == "invalid":
            report.add("error", "variable_format", where,
                       "Invalid variable {{%s}}. Use {{1}}, {{2}}... or lowercase names with underscores; "
                       "no spaces or special characters such as #, $ or %%." % inner, "{{%s}}" % inner)
        elif kind == "named_digits":
            report.add("warning", "named_variable_digits", where,
                       "Named variable {{%s}} contains digits. Meta's docs specify lowercase letters and "
                       "underscores only." % inner, "{{%s}}" % inner)
    if max_params is not None and len(tokens) > max_params:
        report.add("error", "too_many_variables", where,
                   "This component supports at most %d variable; found %d." % (max_params, len(tokens)))

    positional = [int(t[1]) for t in tokens if t[0] == "positional"]
    named = [t[1] for t in tokens if t[0] in ("named", "named_digits")]
    if positional:
        order = []
        for number in positional:
            if number not in order:
                order.append(number)
        if order != list(range(1, len(order) + 1)):
            report.add("error", "non_sequential", where,
                       "Positional variables must be numbered in order starting at {{1}} with no gaps.",
                       " ".join("{{%d}}" % n for n in positional))
        repeated = sorted({n for n in positional if positional.count(n) > 1})
        if repeated:
            report.add("warning", "repeated_variable", where,
                       "A variable is used more than once. Meta's docs don't confirm this is allowed; "
                       "use each variable once to be safe.", ", ".join("{{%d}}" % n for n in repeated),
                       basis="Analysis")
    if named:
        repeated = sorted({n for n in named if named.count(n) > 1})
        if repeated:
            report.add("warning", "repeated_variable", where,
                       "A named variable is used more than once. Meta requires unique parameter names; "
                       "use each name once to be safe.", ", ".join("{{%s}}" % n for n in repeated))

    # Samples
    distinct = _distinct(tokens)
    if distinct:
        values = _sample_values(samples, distinct)
        if isinstance(samples, list) and len(samples) != len(distinct):
            report.add("warning", "sample_count", where,
                       "%d sample value(s) for %d variable(s); provide exactly one per variable."
                       % (len(samples), len(distinct)))
        missing = [v for v in distinct if not str(values.get(v, "")).strip()]
        if missing:
            if strict_samples or samples_provided:
                report.add("error", "missing_sample", where,
                           "Meta requires a sample value for every variable when you submit the template.",
                           ", ".join("{{%s}}" % m for m in missing))
            else:
                report.add("info", "samples_not_checked", where,
                           "No sample values were provided. Meta requires a realistic sample for every variable "
                           "when you submit the template.")
        for key in distinct:
            value = str(values.get(key, ""))
            if not value.strip():
                continue
            if value.strip().lower() in WEAK_SAMPLES or "{{" in value:
                report.add("warning", "weak_sample", where,
                           "Use a realistic sample (for example a real-looking name, order ID, amount or date). "
                           "Reviewers see the samples.", "{{%s}} = %r" % (key, value), basis="Vendor")
            if re.search(r"[\n\t]| {5,}", value):
                report.add("warning", "sample_whitespace", where,
                           "Variable values with line breaks, tabs or 5+ consecutive spaces are commonly "
                           "rejected at send time.", "{{%s}}" % key, basis="Vendor")
    # Reviewers read variable names and samples, so an offer hidden there still counts.
    for key, text in _variable_texts(tokens, samples):
        _scan_wording(report, "%s variable {{%s}}" % (where, key), text, context="variable")
    return tokens


def _hits(text, regexes):
    """Distinct matched terms, keeping the longest form when one hit contains another."""
    hits = []
    for regex in regexes:
        if regex is None:
            continue
        for match in regex.finditer(text):
            term = match.group(0).strip()
            low = term.lower()
            if any(low in h.lower() for h in hits):
                continue
            hits = [h for h in hits if h.lower() not in low] + [term]
    return hits


def _scan_wording(report, where, text, is_button=False, context=None):
    if not text:
        return
    norm = NIQQUD_RE.sub("", text).replace("\u2019", "'")
    plain = _strip_tokens(norm)
    scanned = HE_EXCLUDE_RE.sub(" ", EN_EXCLUDE_RE.sub(" ", plain))
    # Requests for secrets are checked without the promotional exclusions ("credit card number"),
    # but safety advice ("never share your code") doesn't count.
    affirmed = _strip_tokens(NEGATED_RE.sub(" ", norm))
    for key, basis, label, note, en_re, he_re in COMPILED_GROUPS:
        regexes = [en_re, he_re]
        if is_button and key == "sales_cta":
            regexes.append(BUTTON_ONLY_RE)
        hits = _hits(affirmed if key in NEGATION_AWARE else scanned, regexes)
        if not hits:
            if key == "otp":
                advice = _hits(plain, regexes)
                if advice:
                    report.add("info", "safety_advice", where,
                               "One-time-code wording appears only in safety advice (for example 'never share "
                               "your code'). That's fine in a security notice. A template that sends a code must "
                               "be an Authentication template.", ", ".join(advice), basis=basis)
            continue
        if context == "variable":
            message = ("%s in a variable name or sample value (risk signal). Reviewers read names and samples "
                       "as part of the template. %s" % (label, note))
        elif context == "url":
            message = "%s in a link (risk signal). Reviewers read the URL as part of the template. %s" % (label, note)
        elif is_button and key in ("sales_cta", "learn_more", "offer", "upsell", "renewal"):
            message = "%s in a button. Buttons count as content: %s" % (label, note)
        else:
            message = "%s (risk signal; context decides). %s" % (label, note)
        report.add("warning", "wording_" + key, where, message, ", ".join(hits), basis=basis)


def _check_compensation(report, texts):
    """An apology plus a credit, voucher or other compensation is Marketing (Meta's own example)."""
    plain = NIQQUD_RE.sub("", "\n".join(t for t in texts if t)).replace("\u2019", "'")
    apology = _hits(plain, APOLOGY_RES)
    if not apology:
        return
    compensation = _hits(COMPENSATION_EXCLUDE_RE.sub(" ", plain), COMPENSATION_RES)
    if not compensation:
        return
    report.add("warning", "apology_compensation", "template",
               "An apology together with a credit, voucher, gift card or other compensation is Marketing "
               "(Meta's example: 'We apologize for the delay… We have deposited a {{credit}} to your account'). "
               "Send the apology and status as a Utility template, and any compensation as a separate "
               "Marketing template.", "apology: %s; compensation: %s" % (", ".join(apology), ", ".join(compensation)),
               basis="Meta")


def _check_feedback(report, text, tokens):
    plain = NIQQUD_RE.sub("", _strip_tokens(text)).replace("\u2019", "'")
    hits = []
    for regex in FEEDBACK_RES:
        if regex is None:
            continue
        for match in regex.finditer(plain):
            term = match.group(0).strip()
            if term.lower() not in [h.lower() for h in hits]:
                hits.append(term)
    if not hits:
        return
    if len(_distinct(tokens)) <= 1:
        report.add("warning", "generic_feedback", "body",
                   "A generic survey or feedback request is Marketing. Tie it to a specific order, visit or ticket "
                   "the user completed (for example 'order {{2}} delivered on {{3}}').", ", ".join(hits),
                   basis="Meta")
    else:
        report.add("info", "feedback_request", "body",
                   "Feedback requests are Utility only when they name the specific order or interaction. "
                   "Check that a variable does.", ", ".join(hits), basis="Meta")


def _check_text_hygiene(report, where, text, language):
    if not text:
        return
    found = sorted({name for ch, name in BIDI_CONTROLS.items() if ch in text})
    if found:
        report.add("warning", "bidi_controls", where,
                   "Invisible direction-control characters found (often pasted from word processors). "
                   "Remove them; they can break rendering next to variables.", ", ".join(found), basis="Analysis")
    found = sorted({name for ch, name in INVISIBLES.items() if ch in text})
    if found:
        report.add("warning", "invisible_characters", where, "Invisible characters found; remove them.",
                   ", ".join(found), basis="Analysis")
    plain = _strip_tokens(text)
    caps = sorted({w for w in re.findall(r"(?<![A-Za-z0-9])[A-Z]{4,}(?![A-Za-z0-9])", plain)
                   if w not in CAPS_ALLOWLIST})
    if len(caps) >= 2:
        report.add("warning", "all_caps", where, "ALL-CAPS words read as shouting or promotion.",
                   ", ".join(caps), basis="Vendor")
    elif caps:
        report.add("info", "all_caps", where,
                   "An ALL-CAPS word. Fine for a brand name or code; otherwise it reads as shouting.",
                   caps[0], basis="Vendor")
    if re.search(r"[!?]{2,}", plain):
        report.add("warning", "repeated_punctuation", where,
                   "Repeated punctuation (!!, ?!, ???) reads as promotional excitement.",
                   ", ".join(sorted(set(re.findall(r"[!?]{2,}", plain)))), basis="Vendor")
    elif plain.count("!") >= 3:
        report.add("info", "exclamation_marks", where,
                   "Several exclamation marks. One 'Thank you!' is fine (Meta's own examples use it), "
                   "but excitement reads as promotion.", basis="Vendor")
    promo = sorted({ch for ch in text if ch in PROMO_EMOJIS})
    if promo:
        report.add("warning", "promotional_emoji", where,
                   "Celebration or sales emojis read as promotion in a Utility template.", " ".join(promo),
                   basis="Vendor")
    plain_text = _strip_tokens(text)
    reported = set()
    for url in URL_RE.findall(plain_text) + BARE_SHORTENER_RE.findall(plain_text):
        if _domain(url) in SHORTENER_DOMAINS and url not in reported:
            reported.add(url)
            report.add("warning", "url_shortener", where,
                       "Use your own full domain instead of a link shortener.", url, basis="Vendor")
    base = (language or "").split("_")[0].lower()
    if base == "he" or (not base and _script_counts(text)[0] > _script_counts(text)[2]):
        if re.search("[" + HEBREW_LETTER + r"]\{\{", text) or re.search(r"\}\}[" + HEBREW_LETTER + "]", text):
            glued = re.findall("[" + HEBREW_LETTER + r"]+\{\{[^{}]*\}\}|\{\{[^{}]*\}\}[" + HEBREW_LETTER + "]+",
                               text)
            report.add("warning", "hebrew_glued_variable", where,
                       "Hebrew letters attached directly to a variable. Put a word before it "
                       "('בתאריך {{3}}') or use a maqaf ('ב-{{3}}').", ", ".join(glued[:5]), basis="Analysis")
        gendered = sorted(set(HE_GENDERED_RE.findall(NIQQUD_RE.sub("", _strip_tokens(text)))))
        slashed = sorted(set(HE_SLASH_RE.findall(NIQQUD_RE.sub("", _strip_tokens(text)))))
        if gendered or slashed:
            report.add("info", "hebrew_gendered", where,
                       "Possible gendered or slash form. Prefer plural ('לחצו'), impersonal ('ניתן', 'אפשר', "
                       "'יש') or noun forms ('מעקב משלוח').", ", ".join(gendered + slashed), basis="Analysis")


def _check_buttons(report, buttons, strict=True):
    if not buttons:
        return
    if len(buttons) > MAX_BUTTONS:
        report.add("error", "too_many_buttons", "buttons", "At most %d buttons are allowed; found %d."
                   % (MAX_BUTTONS, len(buttons)))
    counts = {}
    for b in buttons:
        counts[b["type"]] = counts.get(b["type"], 0) + 1
    for kind, limit in MAX_BY_TYPE.items():
        if counts.get(kind, 0) > limit:
            report.add("error", "button_type_limit", "buttons",
                       "At most %d %s button(s) allowed; found %d." % (limit, kind, counts[kind]))

    kinds = ["QR" if b["type"] == "QUICK_REPLY" else "OTHER" for b in buttons]
    runs = 1 + sum(1 for a, b in zip(kinds, kinds[1:]) if a != b)
    if "QR" in kinds and "OTHER" in kinds and runs > 2:
        report.add("error", "button_grouping", "buttons",
                   "Quick-reply buttons must be grouped together, before or after all other buttons.",
                   ", ".join(b["type"] for b in buttons))
    if len(buttons) > 3:
        report.add("info", "see_all_options", "buttons",
                   "With more than 3 buttons, only 2 are shown, plus a 'See all options' button.")
    if len(buttons) >= 4 or ("QR" in kinds and "OTHER" in kinds):
        report.add("info", "desktop_visibility", "buttons",
                   "Templates with 4+ buttons, or quick replies mixed with other button types, can't be viewed "
                   "on WhatsApp desktop; users are asked to open them on a phone.")

    for index, b in enumerate(buttons, 1):
        kind = b["type"]
        label = b["text"] if isinstance(b["text"], str) else ""
        where = "button %d (%s%s)" % (index, kind or "?", (" '%s'" % _short(label, 30)) if label else "")
        if kind == "OTP":
            report.add("error", "otp_button", where, "One-time-password buttons belong in Authentication templates.")
            continue
        if kind in ("CATALOG", "MPM", "SPM"):
            report.add("warning", "commerce_button", where,
                       "Catalog and product buttons drive sales and usually mean Marketing.", basis="Analysis")
            continue
        if kind not in MAX_BY_TYPE:
            report.add("info", "button_not_checked", where,
                       "Button type '%s' isn't checked by this validator." % (kind or "(missing)"))
            continue
        if kind != "COPY_CODE":
            if not label.strip():
                report.add("error", "button_label_missing", where, "This button needs a label.")
            elif len(label) > MAX_BUTTON_LABEL:
                report.add("error", "button_label_length", where,
                           "Button labels are limited to %d characters; this one has %d."
                           % (MAX_BUTTON_LABEL, len(label)), label)
            elif len(label) > SOFT_BUTTON_LABEL:
                report.add("info", "button_label_long", where,
                           "Labels over about %d characters may be cut off on some phones." % SOFT_BUTTON_LABEL,
                           label, basis="Vendor")
            if TOKEN_RE.search(label):
                report.add("error", "button_label_variable", where, "Button labels can't contain variables.", label)
            _scan_wording(report, where, label, is_button=True)
        if kind == "URL":
            url = (b["url"] or "").strip()
            if not url:
                report.add("error", "url_missing", where, "URL buttons need a URL.")
                continue
            if len(url) > MAX_URL:
                report.add("error", "url_length", where, "URLs are limited to %d characters." % MAX_URL)
            url_tokens = TOKEN_RE.findall(url)
            if len(url_tokens) > 1:
                report.add("error", "url_variables", where, "A URL button supports only 1 variable.", url)
            if url_tokens and not re.search(r"\{\{[^{}]*\}\}$", url):
                report.add("error", "url_variable_position", where,
                           "The URL variable must be at the very end of the URL.", url)
            if url_tokens and not (b["example"] or "").strip():
                if strict:
                    report.add("error", "url_missing_sample", where,
                               "A URL with a variable needs a sample value (example).", url)
                else:
                    report.add("info", "url_sample_not_checked", where,
                               "Meta requires a sample value for the URL variable when you submit the template.",
                               url)
            if re.match(r"^(?:https?://)?\{\{", url):
                report.add("warning", "url_fully_dynamic", where,
                           "Keep your own domain fixed in the URL; only the end should be a variable.", url,
                           basis="Analysis")
            elif not re.match(r"^https?://", url, re.I):
                report.add("warning", "url_scheme", where, "Use a full URL starting with https://.", url,
                           basis="Analysis")
            if _domain(url) in SHORTENER_DOMAINS:
                report.add("warning", "url_shortener", where,
                           "Use your own full domain instead of a link shortener.", url, basis="Vendor")
            _scan_wording(report, where + " link", "\n".join(_url_words(u) for u in (url, b["example"]) if u),
                          context="url")
        elif kind == "PHONE_NUMBER":
            raw = str(b["phone_number"] or "").strip()
            compact = re.sub(r"[\s\-().]", "", raw)
            if not raw:
                report.add("error", "phone_missing", where, "Phone-number buttons need a phone number.")
            elif not re.fullmatch(r"\+?\d+", compact):
                report.add("error", "phone_format", where, "Use digits only, with an optional leading +.", raw)
            elif compact.lstrip("+").startswith("0"):
                report.add("error", "phone_country_code", where,
                           "Include the country calling code instead of a leading 0 "
                           "(for example 03-1234567 becomes +97231234567).", raw)
            else:
                digits = compact.lstrip("+")
                if digits.startswith("9720"):
                    report.add("warning", "phone_trunk_zero", where,
                               "Drop the 0 after +972 (for example +972-03-1234567 becomes +97231234567).", raw)
                if not 8 <= len(digits) <= 15:
                    report.add("warning", "phone_length", where,
                               "International numbers have 8 to 15 digits including the country code.", raw,
                               basis="Analysis")
        elif kind == "COPY_CODE":
            code = (b["example"] or "").strip()
            if not code:
                report.add("error", "copy_code_missing_sample", where, "Copy-code buttons need an example code.")
            elif len(code) > MAX_COPY_CODE:
                report.add("error", "copy_code_length", where,
                           "Copy-code values are limited to %d characters." % MAX_COPY_CODE, code)
            report.add("warning", "copy_code_button", where,
                       "Copy-code buttons are mostly used for coupon codes, which are Marketing. Use one only for "
                       "a functional code such as a booking reference.", basis="Analysis")


def validate(tpl, label=None):
    """Validate one normalized template and return a Report."""
    strict = tpl["source"] != "text"
    name = tpl.get("name")
    report = Report(label or name or "(unnamed template)")

    # Template-level metadata
    if name is None or str(name).strip() == "":
        if strict:
            report.add("info", "name_missing", "template",
                       "Add a template name: lowercase letters, digits and underscores, up to 512 characters.")
    elif len(str(name)) > MAX_NAME or not NAME_RE.match(str(name)):
        report.add("error", "name_format", "template",
                   "Template names may use only lowercase letters, digits and underscores (up to 512 characters).",
                   str(name))

    language = (tpl.get("language") or "").strip()
    if not language:
        report.add("warning" if strict else "info", "language_missing", "template",
                   "Declare the template language, for example 'he' for Hebrew or 'en_US' for English.")
    elif language not in SUPPORTED_LANGUAGES:
        hint = ""
        lowered = language.lower().replace("-", "_")
        if lowered in ("iw", "he_il", "heb", "hebrew"):
            hint = " Meta's code for Hebrew is 'he'."
        else:
            for code in SUPPORTED_LANGUAGES:
                if code.lower() == lowered:
                    hint = " Did you mean '%s'?" % code
                    break
        report.add("warning", "language_code", "template",
                   "'%s' isn't in Meta's supported-language list (checked %s).%s" % (language, RULES_VERIFIED, hint),
                   language)

    category = tpl.get("category")
    if category:
        upper = str(category).strip().upper()
        if upper not in CATEGORIES:
            report.add("error", "category_value", "template",
                       "Category must be UTILITY, MARKETING or AUTHENTICATION.", str(category))
        elif upper != "UTILITY":
            report.add("info", "category_not_utility", "template",
                       "The declared category is %s. These checks target UTILITY." % upper)
    elif strict:
        report.add("info", "category_missing", "template", "Declare the category: UTILITY.")

    # Header
    header_tokens = []
    header = tpl.get("header")
    if header:
        fmt = header.get("format") or "TEXT"
        if fmt == "TEXT":
            text = header.get("text") or ""
            if not text.strip():
                report.add("error", "header_empty", "header", "A text header needs text.")
            if len(text) > MAX_HEADER:
                report.add("error", "header_length", "header",
                           "Text headers are limited to %d characters; this one has %d." % (MAX_HEADER, len(text)),
                           _short(text))
            if re.search(r"[*_~`]", _strip_tokens(text)):
                report.add("error", "header_markdown", "header",
                           "Don't use Markdown or formatting characters (* _ ~ `) in the header.", text)
            if "\n" in text:
                report.add("error", "header_newline", "header", "The header must be a single line.")
            if count_emojis(text):
                report.add("warning", "header_emoji", "header",
                           "Emojis in a text header are commonly rejected.", text, basis="Vendor")
            header_tokens = _check_variables(report, "header", text, header.get("samples"),
                                             header.get("samples_provided"), strict, max_params=1)
            _scan_wording(report, "header", text)
            _check_text_hygiene(report, "header", text, language)
            report.stats["header_chars"] = len(text)
        elif fmt in MEDIA_HEADER_FORMATS:
            report.add("info", "media_header", "header",
                       "%s header: attach a sample file (header handle) when you submit." % fmt)
        else:
            report.add("error", "header_format", "header",
                       "Header format must be TEXT, IMAGE, VIDEO, DOCUMENT or LOCATION.", fmt)

    # Body
    body = tpl.get("body")
    body_text = (body or {}).get("text") or ""
    if not body_text.strip():
        report.add("error", "body_missing", "body", "Every template needs a body.")
        body_tokens = []
    else:
        if len(body_text) > MAX_BODY:
            report.add("error", "body_length", "body",
                       "The body is limited to %d characters; this one has %d." % (MAX_BODY, len(body_text)))
        elif len(body_text) > SOFT_BODY:
            report.add("warning", "body_length_soft", "body",
                       "Over %d characters. Some stacks enforce 550; short, specific bodies also classify better."
                       % SOFT_BODY, basis="Vendor")
        body_tokens = _check_variables(report, "body", body_text, body.get("samples"), body.get("samples_provided"),
                                       strict)
        stripped = body_text.strip()
        if stripped.startswith("{{"):
            report.add("error", "leading_variable", "body",
                       "The body can't start with a variable (error 2388299). Start with fixed text, "
                       "for example 'Hi {{1}},'.", _short(stripped, 30))
        elif re.match(r"^[\W_]*\{\{", stripped):
            report.add("warning", "leading_variable_soft", "body",
                       "Only punctuation or symbols come before the first variable. Start with a word.",
                       _short(stripped, 30), basis="Analysis")
        if re.search(r"\{\{[^{}]*\}\}$", stripped):
            report.add("error", "trailing_variable", "body",
                       "The body can't end with a variable (error 2388299). End with a fixed sentence.",
                       "…" + stripped[-30:])
        elif re.search(r"\{\{[^{}]*\}\}[\W_]*$", stripped):
            report.add("warning", "trailing_variable_soft", "body",
                       "The body ends with a variable followed only by punctuation. Meta's own examples do this, "
                       "but ending with a fixed sentence is safer.", "…" + stripped[-30:], basis="Analysis")

        fixed_words = [w for w in re.split(r"\s+", _strip_tokens(body_text)) if re.search(r"\w", w)]
        n_vars = len(body_tokens)
        if n_vars:
            if len(fixed_words) < 2 * n_vars + 1:
                report.add("warning", "variable_density", "body",
                           "Many variables for the amount of fixed text (error 2388293 risk). Add fixed words or "
                           "remove variables. Meta doesn't publish the exact ratio.",
                           "%d fixed words, %d variables" % (len(fixed_words), n_vars), basis="Analysis")
            elif len(fixed_words) < 3 * n_vars:
                report.add("info", "variable_density", "body",
                           "Borderline variable density; consider a few more fixed words.",
                           "%d fixed words, %d variables" % (len(fixed_words), n_vars), basis="Analysis")
        if re.search(r"\}\}\s*\{\{", body_text):
            report.add("warning", "adjacent_variables", "body",
                       "Two variables sit next to each other with nothing between them. Separate them with "
                       "fixed words so the message stays specific and clear.", basis="Analysis")
        elif re.search(r"\}\}\s*[,.:;/\-–—]\s*\{\{", body_text):
            report.add("info", "adjacent_variables", "body",
                       "Two variables are separated only by punctuation. Consider fixed words between them "
                       "(for example 'Hi {{1}}, a payment of {{2}}...').", basis="Analysis")

        emojis = count_emojis(body_text)
        if emojis > MAX_EMOJIS:
            report.add("warning", "emoji_count", "body",
                       "More than %d emojis (vendor-reported cap); Utility messages should use few or none."
                       % MAX_EMOJIS, str(emojis), basis="Vendor")
        elif emojis >= 3:
            report.add("info", "emoji_count", "body", "Keep emojis to a minimum in Utility templates.", str(emojis),
                       basis="Vendor")
        if re.search(r"\n\s*\n\s*\n", body_text):
            report.add("info", "blank_lines", "body", "Several blank lines in a row; keep the layout compact.",
                       basis="Vendor")
        if URL_RE.search(_strip_tokens(body_text)):
            report.add("info", "url_in_body", "body",
                       "A link in the body is allowed, but a URL button is usually clearer.", basis="Analysis")

        if body and isinstance(body.get("samples"), (list, dict)) and body_tokens:
            lookup = _sample_values(body["samples"], _distinct(body_tokens))
            expanded = TOKEN_RE.sub(lambda m: str(lookup.get(m.group(1), m.group(0))), body_text)
            report.stats["body_chars_with_samples"] = len(expanded)
            if len(expanded) > MAX_BODY:
                report.add("warning", "expanded_length", "body",
                           "With the sample values filled in, the message is %d characters; keep the sent "
                           "message within %d." % (len(expanded), MAX_BODY), basis="Analysis")

        _scan_wording(report, "body", body_text)
        _check_feedback(report, body_text, body_tokens)
        if not body_tokens:
            report.add("info", "no_variables", "body",
                       "No variables. That's fine for an essential notice sent to everyone affected (an outage, "
                       "a security or policy update); otherwise Utility content must refer to the user's own "
                       "transaction or account.", basis="Meta")
        _check_text_hygiene(report, "body", body_text, language)

        base = language.split("_")[0].lower()
        hebrew, arabic, latin = _script_counts(body_text)
        if hebrew + arabic + latin >= 10 and base:
            if base == "he" and latin > hebrew:
                report.add("warning", "language_mismatch", "body",
                           "The language is 'he' but the text is mostly Latin script.", basis="Vendor")
            elif base not in ("he",) and base not in ARABIC_SCRIPT_LANGS and hebrew > latin:
                report.add("warning", "language_mismatch", "body",
                           "The text looks Hebrew but the language is '%s'. Declare 'he'." % language, basis="Vendor")
            elif base not in ARABIC_SCRIPT_LANGS and arabic > latin and arabic > hebrew:
                report.add("warning", "language_mismatch", "body",
                           "The text looks Arabic-script but the language is '%s'." % language, basis="Vendor")
        if base == "he" and _first_strong(body_text) == "L":
            report.add("warning", "hebrew_starts_latin", "body",
                       "The Hebrew body starts with a Latin word, so some phones may show it left-to-right. "
                       "Start with a Hebrew word.", _short(stripped, 30), basis="Analysis")
        report.stats.update({"body_chars": len(body_text), "body_variables": n_vars,
                             "fixed_words": len(fixed_words), "emojis": emojis})

    # Footer
    footer = tpl.get("footer")
    if footer:
        if len(footer) > MAX_FOOTER:
            report.add("error", "footer_length", "footer",
                       "Footers are limited to %d characters; this one has %d." % (MAX_FOOTER, len(footer)), footer)
        if TOKEN_RE.search(footer) or "{{" in footer:
            report.add("error", "footer_variable", "footer", "Footers can't contain variables.", footer)
        _scan_wording(report, "footer", footer)
        _check_text_hygiene(report, "footer", footer, language)
        report.stats["footer_chars"] = len(footer)

    # Parameter format across header and body
    all_tokens = header_tokens + body_tokens
    has_positional = any(t[0] == "positional" for t in all_tokens)
    has_named = any(t[0] in ("named", "named_digits") for t in all_tokens)
    declared = str(tpl.get("parameter_format") or "").strip().lower()
    if has_positional and has_named:
        report.add("error", "mixed_variable_formats", "template",
                   "Don't mix positional ({{1}}) and named ({{order_id}}) variables in one template.")
    elif declared in ("positional", "named"):
        if (declared == "positional" and has_named) or (declared == "named" and has_positional):
            report.add("error", "parameter_format_mismatch", "template",
                       "parameter_format is '%s' but the template uses the other format." % declared)
    elif declared:
        report.add("error", "parameter_format_value", "template",
                   "parameter_format must be 'positional' or 'named'.", declared)
    elif has_named and tpl["source"] == "api":
        report.add("warning", "parameter_format_missing", "template",
                   "Named variables need \"parameter_format\": \"named\" in the creation payload "
                   "(the default is positional).")

    _check_buttons(report, tpl.get("buttons") or [], strict)
    report.stats["buttons"] = len(tpl.get("buttons") or [])

    texts = []
    if header and (header.get("format") or "TEXT") == "TEXT":
        texts.append(_strip_tokens(header.get("text")))
        texts += [t for _key, t in _variable_texts(header_tokens, header.get("samples"))]
    texts.append(_strip_tokens(body_text))
    texts += [t for _key, t in _variable_texts(body_tokens, (body or {}).get("samples"))]
    texts.append(_strip_tokens(footer))
    for b in tpl.get("buttons") or []:
        texts += [b["text"] if isinstance(b["text"], str) else "", _url_words(b["url"]), _url_words(b["example"])]
    _check_compensation(report, texts)
    return report


# --------------------------------------------------------------------------- output


def render_text(reports):
    lines = []
    headings = {
        "error": "ERRORS (Meta would likely reject the template or refuse the request)",
        "warning": "WARNINGS (risk to the Utility category, or best practice)",
        "info": "NOTES",
    }
    for report in reports:
        data = report.as_dict()
        counts = data["counts"]
        lines.append("WhatsApp template check: %s" % data["template"])
        lines.append("Result: %s (%d errors, %d warnings, %d notes)" % (
            data["result"].upper().replace("_", " "), counts["errors"], counts["warnings"], counts["info"]))
        for severity in ("error", "warning", "info"):
            items = [f for f in data["findings"] if f["severity"] == severity]
            if not items:
                continue
            lines.append("")
            lines.append(headings[severity])
            for f in items:
                lines.append("  - [%s] %s: %s [%s]" % (f["code"], f["where"], f["message"], f["basis"]))
                if f["evidence"]:
                    lines.append("      found: %s" % f["evidence"])
        stats = data["stats"]
        if stats:
            lines.append("")
            lines.append("Stats: " + ", ".join("%s=%s" % (k, v) for k, v in sorted(stats.items())))
        lines.append("")
    lines.append("Mechanical checks only (rules verified %s). The category is a judgment call, and Meta makes "
                 "the final decision." % RULES_VERIFIED)
    return "\n".join(lines)


def render_json(reports):
    payload = {
        "tool": "validate_template",
        "version": VERSION,
        "rules_verified": RULES_VERIFIED,
        "templates": [r.as_dict() for r in reports],
        "note": "Mechanical checks only. The category is a judgment call, and Meta makes the final decision.",
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def _parse_button_flag(spec):
    parts = spec.split(":", 2)
    kind = parts[0]
    button = {"type": kind, "text": parts[1] if len(parts) > 1 else ""}
    if len(parts) > 2:
        normalized = kind.strip().upper()
        if normalized in ("URL", "LINK"):
            button["url"] = parts[2]
        elif normalized in ("PHONE_NUMBER", "PHONE", "CALL"):
            button["phone_number"] = parts[2]
        else:
            button["example"] = parts[2]
    return button


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Mechanical checks for WhatsApp templates aimed at Meta's Utility category. "
                    "Never submits anything; Meta makes the final category decision.")
    parser.add_argument("path", nargs="?", help="JSON file with a template (or a list of templates); '-' for stdin")
    parser.add_argument("--text", help="Body text to check instead of a JSON file")
    parser.add_argument("--header", help="Text header (with --text)")
    parser.add_argument("--footer", help="Footer (with --text)")
    parser.add_argument("--language", help="Language code, for example he or en_US (with --text)")
    parser.add_argument("--name", help="Template name (with --text)")
    parser.add_argument("--sample", action="append", default=None,
                        help="Body sample value, repeat in variable order (with --text)")
    parser.add_argument("--button", action="append", default=None,
                        help="TYPE:LABEL[:URL|PHONE|CODE], for example 'URL:Track order:https://example.com/t/{{1}}'")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="Output format")
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    args = parser.parse_args(argv)

    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    try:
        if args.text is not None:
            data = {"body": args.text, "language": args.language, "name": args.name}
            if args.sample:
                data["body"] = {"text": args.text, "examples": args.sample}
            if args.header is not None:
                data["header"] = args.header
            if args.footer is not None:
                data["footer"] = args.footer
            if args.button:
                data["buttons"] = [_parse_button_flag(b) for b in args.button]
            templates = [normalize(data, source="text")]
        elif args.path:
            if args.path == "-":
                raw = sys.stdin.read()
            else:
                with open(args.path, encoding="utf-8-sig") as handle:
                    raw = handle.read()
            if not raw.strip():
                raise TemplateError("No template input received. Pass a JSON file, '-' with JSON on stdin, or --text.")
            data = json.loads(raw)
            if (isinstance(data, dict) and isinstance(data.get("data"), list)
                    and not any(key in data for key in ("components", "body"))):
                data = data["data"]  # Meta's GET .../message_templates response
            items = data if isinstance(data, list) else [data]
            if not items:
                raise TemplateError("The JSON list is empty.")
            templates = [normalize(item) for item in items]
        else:
            parser.print_usage(sys.stderr)
            print("error: give a JSON file path, '-' for stdin, or --text", file=sys.stderr)
            return 2
        reports = [validate(t, label=t.get("name") or ("template %d" % (i + 1) if len(templates) > 1 else None))
                   for i, t in enumerate(templates)]
        output = render_json(reports) if args.format == "json" else render_text(reports)
    except (OSError, ValueError, TemplateError) as exc:
        print("Could not read the template: %s" % exc, file=sys.stderr)
        return 2
    except Exception as exc:  # never end with a traceback; the skill falls back to the manual checklist
        print("Internal error while checking the template (%s: %s). Use the manual checklist instead."
              % (type(exc).__name__, exc), file=sys.stderr)
        return 2

    print(output)
    return 1 if any(r.count("error") for r in reports) else 0


if __name__ == "__main__":
    sys.exit(main())
