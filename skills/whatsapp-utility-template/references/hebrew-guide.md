# Hebrew and Israel guide

Read this for any Hebrew template or Israeli audience. Unless a line is labeled **[Meta]**, it is **[Analysis]**: practical guidance applying Meta's rules to Hebrew, not something Meta states.

## 1. Language code and versions

- **Hebrew is `he`** [Meta]. `iw` is an old code that Meta doesn't list.
- Each language is a separate version under the same template name [Meta]. Meta doesn't translate, so write and review the Hebrew version as Hebrew.
- Declare `he` when the running text is Hebrew, even if it contains English brand names, order IDs or URLs.
- Declaring `en`/`en_US` for Hebrew text is a common rejection reason [Vendor].

## 2. RTL text with {{n}} variables

- **Start Hebrew bodies with a Hebrew word.** The paragraph direction follows the first strong character (Unicode Bidirectional Algorithm). A body that starts with a Latin brand name or "Hi" can render left-to-right on some phones. Write "שלום {{1}}," rather than "Hi {{1}},".
- **Don't glue prefix letters to a variable.** The prefixes ב, ל, מ, ה, ו, ש and כ produce strings like "ב{{3}}". These read awkwardly and can render oddly when the value is Latin or numeric. Instead:
  - put a noun before the variable: "בתאריך {{3}}", "בשעה {{4}}", "בסניף {{5}}", "עבור חשבונית {{2}}"; or
  - use a maqaf: "ב-{{3}}".
- **Surround the specifics with Hebrew words.** Keep numbers, IDs, amounts and dates inside variables. End the body with a fixed Hebrew sentence and a period.
- **Strip invisible direction characters** that come in when text is pasted from word processors. Reviewers can't see them, and they can end up next to or inside variable values:
  - U+200E LRM and U+200F RLM
  - U+202A–U+202E (embeddings and overrides)
  - U+2066–U+2069 (isolates)

## 3. Gender-neutral phrasing

A Utility template goes to everyone, so address everyone:

| Technique | Instead of | Use |
| --- | --- | --- |
| Plural imperative | "לחץ על הכפתור" | "לחצו על הכפתור" |
| Impersonal construction | "תוכל לעקוב" | "ניתן לעקוב" / "אפשר לעקוב" / "יש לאשר" |
| Noun-based button labels | "עקוב אחרי המשלוח" | "מעקב משלוח", "צפייה בחשבונית", "תשלום חשבונית", "שינוי מועד", "אישור הגעה" |
| Forms spelled the same for both genders (without vowel points) | — | "הזמנת", "ביצעת", "שלך", "אליך", "חשבונך", "עבורך" |
| No slash forms, especially in buttons | "לחץ/י" | A noun or a plural form |

## 4. Formats for Israeli audiences

| Item | Recommended | Sample value |
| --- | --- | --- |
| Currency | Put the amount **and** the ₪ sign inside the variable value; don't hard-code ₪ next to {{n}} | "₪1,299.90" |
| Dates | DD/MM/YYYY, or a written date | "14/03/2027", "14 במרץ 2027" |
| Times | 24-hour clock | "14:30" |
| Phone button | International format, +972 without the leading 0 [Meta] | "+97231234567" (not "03-1234567") |
| Names | Realistic Israeli names | "נועה", "יוסי כהן" |
| Order and tracking IDs | Realistic formats | "IL-48213", "RR123456789IL" |
| Card | Last 4 digits only | "4580" |

## 5. Phrase bank (fixed text that works)

**Openers:**

- "שלום {{1}}," (the default)
- "שלום {{1}}, ההזמנה {{2}}…"
- "זוהי תזכורת ל…"
- For an essential notice to everyone: "עדכנו את … בתאריך {{1}}."

**Fixed closing sentences:**

- "אפשר לעקוב אחרי המשלוח בכפתור למטה."
- "אפשר לאשר הגעה או לשנות את המועד בכפתורים למטה."
- "לשאלות אפשר להשיב להודעה זו."
- "אם התשלום כבר בוצע, אין צורך לעשות דבר."
- "נעדכן כאן כשההזמנה תצא למשלוח."
- "הקבלה מצורפת להודעה זו."
- "אפשר להוסיף פרטים בתשובה להודעה זו."

**Functional button labels** (nouns, short): מעקב משלוח, צפייה בהזמנה, צפייה בחשבונית, תשלום חשבונית, הורדת קבלה, אישור הגעה, שינוי מועד, ביטול התור, בחירת מועד, אבטחת החשבון, אבטחת הכרטיס, מדיניות הפרטיות, שיחה עם נציג (phone).

**Neutral replacements for risky phrasing:**

| Risky | Neutral |
| --- | --- |
| "חדשו עכשיו!" | "המנוי {{2}} יסתיים בתאריך {{3}}." |
| "מתנצלים! קיבלתם זיכוי של 20 ₪" | "אנו מתנצלים על העיכוב. מועד המסירה המעודכן: {{3}}." |
| "איך היה? דרגו אותנו!" | "איך הייתה חוויית המסירה של הזמנה {{2}}? אפשר לדרג בכפתורים למטה." |
| "לחצו כאן לפרטים נוספים" | "פרטי השינויים זמינים בכפתור למטה." |
| "משלוח חינם!" (inside an order update) | Omit it, or show the fact as a value: "דמי משלוח: {{4}}" with the sample "₪0" |

## 6. Hebrew contamination lexicon

These are **risk signals**, not automatic verdicts; context decides. If any of them appears, ask: *does this push a sale, an upgrade, a renewal or re-engagement?*

| Hebrew | Meaning | Why it's risky |
| --- | --- | --- |
| מבצע, סייל | sale / promotion | Promotional |
| הנחה, % הנחה | discount | An offer |
| קופון, קוד קופון, קוד הנחה | coupon / discount code | An offer |
| בלעדי, בלעדית | exclusive | Persuasive |
| רק היום, לזמן מוגבל, עד גמר המלאי | today only / limited time / while stocks last | Urgency |
| מהרו, אל תפספסו, אל תחמיצו | hurry / don't miss out | Urgent call to action |
| חינם, בחינם, מתנה | free / gift | An offer (but Meta's "free vaccine" example shows that context decides) |
| הטבה, הטבות | perk / benefit | An offer |
| הזדמנות | opportunity | Persuasive |
| במחיר מיוחד, מחיר מיוחד | special price | An offer |
| שדרוג, שדרגו | upgrade | Upsell (Meta's "upgrade to our premium cabin" example) |
| מומלץ לך, אולי יעניין אותך, מוצרים נוספים | recommended for you / you may like / more products | Cross-sell |
| התגעגענו, מזמן לא ראינו אותך | we miss you / haven't seen you in a while | Re-engagement |
| העגלה שלך מחכה, השארת מוצרים בעגלה | your cart is waiting / you left items in your cart | Retargeting |
| חדשו עכשיו, חידוש המנוי בהנחה | renew now / discounted renewal | Securing a renewal |
| קנו עכשיו, לרכישה, לחנות, גלו עוד | buy now / to purchase / to the store / discover more | Persuasive call to action, including in buttons |
| חדש!, השקה, קולקציה חדשה | new! / launch / new collection | Awareness |
| מזל טוב!, חג שמח (alone) | congratulations / happy holidays | Unclear or relationship-only content |
| זיכוי לקנייה הבאה, קרדיט | store credit | An incentive (apology plus credit is Marketing) |
| לקנייה הבאה, להזמנה הבאה, שובר, תו קנייה | for your next purchase or order, voucher, gift voucher | An incentive |
| קוד אימות, קוד חד-פעמי, סיסמה חד-פעמית | verification / one-time code | Authentication only |
| פרסומת | "advertisement" (the Israeli legal marker) | If the message needs it under Israeli law, it is Marketing by definition (§8) |

**Not a problem.** The validator avoids flagging these; don't flag them by hand either:

- "בהנחה ש…" means "assuming that", not a discount.
- "מבצעים עבודות תחזוקה" means "carrying out maintenance", not a sale.
- "זיכוי לכרטיס" or "זיכוי כספי" is a refund of money owed, which is Utility. A credit on a club or gift card ("זיכוי בכרטיס המועדון") is store credit, so it is still flagged.
- "שדרגנו את המערכת" in a maintenance notice is not an upsell.
- Safety advice such as "אין למסור את קוד האימות לאף אחד" is fine in a security notice. Only a message that sends a code needs an Authentication template.

## 7. Israel on Meta's rate card [Meta]

- Israel is a named market (country code 972). Each delivered utility message costs $0.0053, against $0.0353 for marketing (USD rate card effective 1 Oct 2026; unchanged on the 1 Jan 2027 card).
- Utility volume tiers start above 100,000 messages a month.
- The shekel (ILS) isn't one of Meta's billing currencies. Check which currency the account is billed in.

## 8. Israeli anti-spam law (not legal advice)

Section 30A of Israel's Communications (Telecommunications and Broadcasting) Law, 1982, is known as the "Spam Law" (חוק הספאם). It restricts **advertisements** (דבר פרסומת) sent by electronic message without the recipient's **prior explicit consent**, with narrow exceptions [Vendor]:

- An advertisement must be marked with the word **"פרסומת"** at the start.
- It must identify the sender and give a way to refuse future messages.
- Courts may award statutory damages of **up to ₪1,000 per message**, without proof of damage.
- Israeli practitioners recommend treating WhatsApp the same way.

What this means here:

- Genuine Utility messages, which are transactional, specific and non-promotional, are generally not advertisements.
- A "utility" template with a promotional add-on is Marketing to Meta, and **may also be an advertisement under Israeli law**.
- Always add: this isn't legal advice; consult an Israeli lawyer for a specific case.

## Sources

- Meta, Supported languages: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/supported-languages
- Meta, Template components (phone format): https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components
- Meta, Pricing: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- Unicode Standard Annex #9 (bidirectional text): https://www.unicode.org/reports/tr9/
- QuickWA, WhatsApp marketing rules in Israel: https://quickwa.com/blog/whatsapp-marketing-rules-israel
- LawBuzz, article on the Israeli Spam Law (section 30A): https://www.lawbuzz.co.il/lawnews/1252620/
