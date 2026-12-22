# Output format

Use this structure for every answer, in the user's language. Keep technical terms in English: UTILITY, MARKETING, QUICK_REPLY, URL and error codes.

## 1. Labels and headings

**Predicted category.** Use exactly one label:

| English | Hebrew | When |
| --- | --- | --- |
| Likely Utility | צפויה להיות Utility (הודעת שירות) | Passes both parts of the test and the mechanics |
| At risk | בסיכון: עלולה להיות מסווגת כ-Marketing | Utility intent, but something could tip a reviewer |
| Likely Marketing | צפויה להיות Marketing (שיווק) | Promotional, retargeting, relationship-only or mixed |
| Should be Authentication | צריכה להיות Authentication (אימות) | Delivers a one-time passcode or login code |

**Issue severity:**

| English | Hebrew | Meaning |
| --- | --- | --- |
| Hard violation | הפרה חוסמת | Meta would reject the template or the send would fail (validator errors) |
| Category risk | סיכון לקטגוריה | Could make the template Marketing |
| Polish | שיפור | Best practice |

**Section headings:**

| English | Hebrew |
| --- | --- |
| Predicted category | קטגוריה צפויה |
| Mechanical check | בדיקה מכנית |
| Issues found | בעיות שנמצאו |
| Fixed template / Proposed template | התבנית המתוקנת / התבנית המוצעת |
| Variables and samples | משתנים וערכים לדוגמה |
| Cloud API JSON | JSON ל-Cloud API |
| Before you submit | לפני ההגשה |
| Assumptions | הנחות |

**Mechanical check results:**

| Validator | English | Hebrew |
| --- | --- | --- |
| PASS | Passed | עברה |
| PASS WITH WARNINGS | Passed with warnings | עברה עם אזהרות |
| FAIL | Failed | נכשלה |
| Script couldn't run | Done by hand (the script couldn't run) | בוצעה ידנית (לא ניתן היה להריץ את הסקריפט) |

Never invent validator output. If you checked by hand, say so.

## 2. Check-and-fix answer (English)

````markdown
**Predicted category: Likely Marketing**
The order confirmation itself is transactional, but the coupon makes it mixed content, and Meta treats mixed content as Marketing.

**Mechanical check:** Failed: 1 error, 3 warnings.

**Issues found**

| Severity | Element | Problem | Fix |
| --- | --- | --- | --- |
| Hard violation | Body | Starts with the variable `{{1}}` | Start with fixed text: "Hi {{1}}, …" |
| Category risk | Body | "Use code COMEBACK10 for 10% off next time" is an offer | Delete it. Send offers as a separate Marketing template |
| Category risk | Button | "Shop now" is a sales button | Replace it with "View order" |
| Polish | Body | 🎉 adds a promotional tone | Remove it |

**Fixed template**

- Name: `order_confirmed`
- Language: `en_US`
- Category: `UTILITY`
- Body:

```
Hi {{1}}, your order {{2}} for {{3}} is confirmed. We'll message you when it ships.
```

- Button (URL): View order → `https://example.com/orders/{{1}}`

**Variables and samples**

| Variable | Contains | Sample |
| --- | --- | --- |
| `{{1}}` | Customer's first name | Noa |
| `{{2}}` | Order number | ORD-48213 |
| `{{3}}` | Order total | $129.90 |
| URL `{{1}}` | Order number | ORD-48213 |

**Mechanical check of the fixed version:** Passed: 0 errors, 0 warnings.

**Before you submit**

- Confirm these customers opted in to WhatsApp messages from you. Utility needs opt-in too.
- If you also want to send the coupon, use a separate Marketing template, and only for people who opted in to marketing.
- After approval, check the category Meta assigned in WhatsApp Manager.

*Meta makes the final category decision at review; this is a prediction, not a guarantee.*
````

## 3. Check-and-fix answer (Hebrew)

````markdown
**קטגוריה צפויה: צפויה להיות Marketing (שיווק)**
עדכון המשלוח עצמו הוא הודעת שירות, אבל המשפט על הקולקציה החדשה והקריאה "מהרו" הופכים את התבנית לתוכן מעורב, ו-Meta מסווגת תוכן מעורב כ-Marketing.

**בדיקה מכנית:** נכשלה: שגיאה אחת, 3 אזהרות.

**בעיות שנמצאו**

| חומרה | רכיב | הבעיה | התיקון |
| --- | --- | --- | --- |
| הפרה חוסמת | גוף ההודעה | ההודעה מסתיימת במשתנה `{{1}}` | לסיים במשפט קבוע |
| סיכון לקטגוריה | גוף ההודעה | "הקולקציה החדשה כבר באתר" מקדם מוצרים | למחוק את המשפט |
| סיכון לקטגוריה | גוף ההודעה | "מהרו לפני שייגמר" יוצר דחיפות שיווקית | למחוק |
| סיכון לקטגוריה | כפתור | "לחנות" הוא כפתור מכירה | "מעקב משלוח" |

**התבנית המתוקנת**

- שם: `order_shipped_he`
- שפה: `he`
- קטגוריה: `UTILITY`
- גוף ההודעה:

```
שלום {{1}}, ההזמנה {{2}} יצאה למשלוח. מספר המעקב: {{3}}. אפשר לעקוב אחרי המשלוח בכפתור למטה.
```

- כפתור (URL): מעקב משלוח ← `https://example.co.il/track/{{1}}`

**משתנים וערכים לדוגמה**

| משתנה | מה הוא מכיל | ערך לדוגמה |
| --- | --- | --- |
| `{{1}}` | שם פרטי | נועה |
| `{{2}}` | מספר הזמנה | IL-48213 |
| `{{3}}` | מספר מעקב | RR123456789IL |
| `{{1}}` בכתובת | מספר הזמנה | IL-48213 |

**בדיקה מכנית של הגרסה המתוקנת:** עברה: 0 שגיאות, 0 אזהרות.

**לפני ההגשה**

- יש לוודא שהלקוחות נתנו הסכמה (opt-in) לקבל הודעות בוואטסאפ. גם הודעות שירות דורשות הסכמה.
- כדי לפרסם את הקולקציה, יש להשתמש בתבנית Marketing נפרדת ולשלוח אותה רק למי שהסכים לקבל דברי פרסומת.
- אחרי האישור, כדאי לבדוק ב-WhatsApp Manager באיזו קטגוריה Meta אישרה את התבנית.

*ההחלטה הסופית על הקטגוריה היא של Meta בזמן הבדיקה; זו הערכה בלבד ולא התחייבות.*
````

In Hebrew answers, a code block may be displayed left-aligned. This doesn't change the text that gets copied.

## 4. Draft answer

Use the same structure without **Issues found**:

1. If you filled in details the user didn't give, start with **Assumptions**: the business name, the language, the buttons and the URL domain.
2. **Predicted category**, then the **Proposed template**, **Variables and samples**, the mechanical check, **Before you submit** and the closing line.
3. Offer 1 or 2 variants only if they help, for example with and without a button.

If the request is inherently Marketing, say so first. Then offer either a genuine Utility notice from inside the request, or a Marketing template for people who opted in to marketing.

## 5. Split answer

When the message mixes a notice with an offer and the business wants both:

1. **Predicted category: Likely Marketing**, because of the offer.
2. **Template A, Utility:** the notice, presented in full as above.
3. **Template B, Marketing:** the offer, presented in full. Say that:
   - it's billed as Marketing;
   - it's sent only to people who opted in to marketing;
   - in Israel, an advertisement needs prior consent, the word "פרסומת", the sender's identity and an opt-out (not legal advice).
4. Run the validator on both. Template B is expected to show wording warnings, so say that this is intended.

## 6. Should be Authentication

Say that one-time passcodes and login codes must use Meta's **Authentication** template type, which has its own format and one-time-password buttons. Since 1 Dec 2026, Meta rejects a utility or marketing template that should be Authentication. Don't draft the code as a Utility template. If the message also carries other information, such as an order update, offer that part as a separate Utility template.

## 7. Cloud API JSON

Include the JSON when the user is technical or asks for it. Otherwise offer it in one line. Use the structure below and fill in the real samples.

### 7.1 Positional variables, text header and URL button

```json
{
  "name": "order_shipped",
  "language": "en_US",
  "category": "utility",
  "components": [
    {
      "type": "header",
      "format": "text",
      "text": "Order {{1}} has shipped",
      "example": {"header_text": ["ORD-48213"]}
    },
    {
      "type": "body",
      "text": "Hi {{1}}, order {{2}} has shipped with {{3}}. Expected delivery: {{4}}. Tap below to track it.",
      "example": {"body_text": [["Noa", "ORD-48213", "DHL Express", "14 March 2027"]]}
    },
    {
      "type": "footer",
      "text": "Questions? Reply to this message."
    },
    {
      "type": "buttons",
      "buttons": [
        {
          "type": "url",
          "text": "Track order",
          "url": "https://example.com/track/{{1}}",
          "example": ["https://example.com/track/ORD-48213"]
        }
      ]
    }
  ]
}
```

### 7.2 Named variables (Hebrew) with quick replies

```json
{
  "name": "appointment_reminder_he",
  "language": "he",
  "category": "utility",
  "parameter_format": "named",
  "components": [
    {
      "type": "body",
      "text": "שלום {{customer_name}}, זוהי תזכורת לתור שנקבע עבורך: {{service}} בתאריך {{date}} בשעה {{time}}. אפשר לאשר הגעה או לשנות את המועד בכפתורים למטה.",
      "example": {
        "body_text_named_params": [
          {"param_name": "customer_name", "example": "נועה"},
          {"param_name": "service", "example": "בדיקת שיניים"},
          {"param_name": "date", "example": "14/03/2027"},
          {"param_name": "time", "example": "11:00"}
        ]
      }
    },
    {
      "type": "buttons",
      "buttons": [
        {"type": "quick_reply", "text": "אישור הגעה"},
        {"type": "quick_reply", "text": "שינוי מועד"}
      ]
    }
  ]
}
```

### 7.3 Document header and phone button (Hebrew)

```json
{
  "name": "payment_received_he",
  "language": "he",
  "category": "utility",
  "components": [
    {
      "type": "header",
      "format": "document",
      "example": {"header_handle": ["<HEADER_HANDLE>"]}
    },
    {
      "type": "body",
      "text": "שלום {{1}}, התקבל תשלום בסך {{2}} עבור חשבונית {{3}}. הקבלה מצורפת להודעה זו.",
      "example": {"body_text": [["נועה", "₪1,299.90", "2027-0042"]]}
    },
    {
      "type": "buttons",
      "buttons": [
        {"type": "phone_number", "text": "שירות לקוחות", "phone_number": "+97231234567"}
      ]
    }
  ]
}
```

### Notes on the payload

- **Submitting.** The user or their developer submits the payload with `POST https://graph.facebook.com/<API_VERSION>/<WABA_ID>/message_templates`. `<WABA_ID>` is the WhatsApp Business Account ID. This skill never sends the request.
- **Positional samples.** `body_text` is a list containing **one** list of samples, in variable order.
- **Named samples.** Named variables need `"parameter_format": "named"` and `body_text_named_params`. A text header with a named variable uses `header_text_named_params`. Use lowercase letters and underscores in names, and never mix named and positional variables.
- **URL samples.** A URL with a variable needs `example`. Use a full sample URL, as Meta's property table describes. Meta's own JSON example shows only the variable's value.
- **Media headers.** A media header needs `header_handle`: a handle from Meta's Resumable Upload API, not a public link. Leave `<HEADER_HANDLE>` as a placeholder.
- **Case of values.** Meta's examples use both lowercase (`utility`, `quick_reply`) and uppercase (`UTILITY`, `QUICK_REPLY`) values, and its API responses return uppercase. The validator accepts both.
- **Button order.** Keep quick replies together and call-to-action buttons (URL, phone, copy code) together. Don't interleave the two groups.

## 8. Before you submit (pick 3–5 that matter)

| English | Hebrew |
| --- | --- |
| Recipients opted in to WhatsApp messages from you. Utility needs opt-in too. | הנמענים נתנו הסכמה (opt-in) לקבל הודעות בוואטסאפ. גם הודעות שירות דורשות הסכמה. |
| If a Template Library template fits, it's the most reliable path to Utility. | אם יש תבנית מתאימה ב-Template Library, זו הדרך הבטוחה ביותר ל-Utility. |
| Sample values are realistic. Reviewers read them, so no "test" or "xxx". | הערכים לדוגמה מציאותיים. הבודקים קוראים אותם, ולכן לא "test" או "xxx". |
| Each language is a separate version under the same name. Hebrew is `he`. | כל שפה היא גרסה נפרדת תחת אותו שם. קוד השפה לעברית הוא `he`. |
| Don't add offers later through variables or links. Meta re-checks approved templates and can change their category. | אין להוסיף מבצעים בהמשך דרך משתנים או קישורים. Meta בודקת תבניות גם אחרי האישור ועשויה לשנות את הקטגוריה שלהן. |
| After approval, check the assigned category. If it changed to Marketing, you have 60 days to request a review. | אחרי האישור, יש לבדוק את הקטגוריה שנקבעה. אם היא שונתה ל-Marketing, יש 60 יום לבקש בדיקה חוזרת. |
| Watch the template's quality rating. Low-rated templates can be paused. | כדאי לעקוב אחרי דירוג האיכות של התבנית. תבנית עם דירוג נמוך עלולה להיות מושהית. |
| A promotional message in Israel needs prior consent and the word "פרסומת" (not legal advice). | הודעה פרסומית בישראל דורשת הסכמה מראש ואת המילה "פרסומת" (אין לראות בכך ייעוץ משפטי). |

## 9. Closing line

Always end the answer with this line, in the user's language:

- English: *Meta makes the final category decision at review; this is a prediction, not a guarantee.*
- Hebrew: *ההחלטה הסופית על הקטגוריה היא של Meta בזמן הבדיקה; זו הערכה בלבד ולא התחייבות.*
