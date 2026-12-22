# Component limits, mechanics and validator findings

Use this reference to interpret `scripts/validate_template.py` output, answer questions about mechanics, and explain Meta error codes. A mechanical violation gets a template **rejected** whatever its category.

Labels:

- **[Meta]**: Meta's documentation.
- **[Vendor]**: practitioner reports.
- **[Analysis]**: our inference.

Last verified: **22 December 2026**.

## 1. Components [Meta]

- **Header:** optional, at most 1. It can be text, image, video, document or location.
  - Media headers need a sample file, uploaded to get a header handle, at submission.
- **Body:** required, exactly 1.
- **Footer:** optional, at most 1.
- **Buttons:** up to 10, in one buttons component. The types are quick reply, URL, phone number and copy code.
- A Utility template may also carry a call-permission-request component, which can't be combined with other interactive components.

## 2. Official limits

| Element | Limit | Notes | Basis |
| --- | --- | --- | --- |
| Template name | ≤ 512 characters; lowercase letters, digits, underscores | The same name can exist in several languages | [Meta] |
| Text header | ≤ 60 characters; at most 1 variable | No Markdown special characters; one line | [Meta] |
| Body | ≤ 1,024 characters | Multiple variables allowed | [Meta] |
| Footer | ≤ 60 characters | No variables | [Meta] |
| Buttons, total | ≤ 10 | Quick reply ≤ 10, URL ≤ 2, phone ≤ 1, copy code ≤ 1 | [Meta] |
| Button label | ≤ 40 characters | Aim for ≤ 25 so labels aren't cut off on phones [Vendor] | [Meta] |
| URL button | URL ≤ 2,000 characters; at most 1 variable, **at the end** | Percent-encode special characters in the value when sending | [Meta] |
| Phone button | Include the country calling code; a leading "+" is optional | 03-1234567 becomes +97231234567 | [Meta] |
| Copy-code example | ≤ 20 characters | — | [Meta] |
| Templates per account | 250, or up to 6,000 for a verified business portfolio with an approved display name | Error 2388019 when the limit is reached | [Meta] |

### The 550-character discrepancy

- Meta's review page says body limits "vary by format and tag", and that emojis "may be limited", without publishing numbers [Meta].
- Vendors report a 550-character body cap and a 10-emoji cap for Marketing and Utility on Cloud API and MM Lite API from 27 March 2025. Some stacks enforce 512 for Utility [Vendor].
- Meta's components reference says 1,024 [Meta].

**Practice [Analysis]:** keep Utility bodies well under 550 characters, with few or no emojis. Short, specific bodies also classify better.

## 3. Variables and samples [Meta]

Meta rejects templates that:

- **start or end with a variable** (error 2388299)
- use **non-sequential** positional variables, such as {{1}} then {{3}}
- have **too many variables for their length** (error 2388293). Meta doesn't publish the ratio.
- have **mismatched braces** or **special characters inside the braces**, such as #, $, % or spaces
- **omit a sample value** for any variable. Samples are required at creation, and reviewers read them.

**Two parameter formats. Never mix them in one template:**

- **Positional** (the default): `{{1}}`, `{{2}}`, …, in order, starting at 1.
- **Named**: for example `{{order_number}}`.
  - Use lowercase letters and underscores, with each name unique.
  - Declare `"parameter_format": "named"` in the creation payload.
  - Give samples in `body_text_named_params` (see `output-format.md`).

**Leading and trailing variables.** Error 2388299 concerns the very first or last token. Meta's own examples end with "…delivery date is {{date}}.", so a final period after a variable isn't automatically fatal. The safest pattern is still to:

- start with fixed words ("Hi {{1}}," or "שלום {{1}},"), and
- end with a fixed sentence.

**Good samples:**

- Use realistic values: "Noa", "ORD-48213", "$129.90", "14 March 2027", "11:00"; in Hebrew, "נועה", "IL-48213", "₪1,299.90", "14/03/2027".
- Avoid "test", "xxx" or "123".
- Values with line breaks, tabs or 5+ consecutive spaces are commonly rejected at send time [Vendor].

**Send-time errors [Meta]:**

| Code | Meaning |
| --- | --- |
| 132000 | The number of parameters doesn't match the template |
| 132001 | The template doesn't exist in that language, or isn't approved |
| 132012 | A parameter value isn't in the expected format |
| 132015 | The template is paused |
| 132018 | A parameter problem in the template (v23.0+) |
| 131064 | Classification-violation rate limit (utility misuse enforcement) |

Template Library templates also check the length of parameter values when you send them [Meta].

## 4. Buttons [Meta unless marked]

- **Keep buttons functional.** Buttons are part of the template's intent, so a "Shop now" button makes a neutral body Marketing [Vendor]. Use labels such as:
  - Track order, View invoice, Pay invoice, Reschedule, Confirm, Secure account, Download receipt
  - in Hebrew: מעקב משלוח, צפייה בחשבונית, תשלום חשבונית, שינוי מועד, אישור הגעה, אבטחת החשבון
- **Group quick replies.** When quick replies are mixed with other buttons, they must form one group, before or after the rest.
  - Valid: QR, QR · QR, QR, URL, Phone · URL, Phone, QR, QR.
  - Invalid: QR, URL, QR · URL, QR, URL.
  - Some platforms are stricter than Meta, for example allowing only 1 URL plus 1 phone [Vendor].
- **More than 3 buttons:** only 2 are shown, plus a "See all options" button.
- **WhatsApp desktop:** templates with 4 or more buttons, or with a quick reply plus another button type, can't be viewed there. Users are asked to open them on a phone.
- **URL buttons:** at most one variable, and only at the very end, as in `https://www.example.com/track/{{1}}`.
  - Keep your own domain fixed.
  - Provide a full sample URL.
- **Phone buttons:** use international format, such as +97231234567.
- **Copy code:** mostly used for coupons, which are Marketing. Use it only for a functional code, such as a booking reference.
- **One-time-password buttons** belong to Authentication templates.

## 5. Content hygiene

| Area | Do | Don't | Basis |
| --- | --- | --- | --- |
| Tone | Polite, neutral, factual. An occasional "Thank you!" is fine. | Persuasive, urgent or celebratory copy ("Hurry!", "🎉🎉🎉") | [Meta] [Vendor] |
| Links | Your own full domain | URL shorteners (bit.ly and similar), third-party domains | [Vendor] |
| Formatting | Clean sentences | ALL CAPS, "!!!", "???", trailing blank lines | [Vendor] |
| Language | A language code that matches the text | Tagging English while writing Hebrew | [Vendor] |
| Sensitive data | Show only the last 4 digits | Asking for full card, account or ID numbers, passwords or one-time codes | [Meta] |
| Threats | State facts and deadlines neutrally | "Pay now or we take legal action" | [Meta] |
| Duplicates | Make each template distinct | Re-submitting near-identical wording | [Meta] |

Meta doesn't translate templates. Submit each language as its own version under the same name, with the matching language code (Hebrew: `he`).

## 6. Creation errors [Meta]

| Code | Meaning | Typical fix |
| --- | --- | --- |
| 2388040 | A field is longer than allowed (the error names the field) | Shorten the header, body, footer or label |
| 2388047 | Header format is invalid | Plain one-line text, at most 1 variable, no Markdown |
| 2388072 | Body format is invalid | Check braces, variable format and sequence |
| 2388073 | Footer format is invalid | No variables, at most 60 characters |
| 2388293 | Too many variables for the length | Add fixed words, or remove variables |
| 2388299 | The body starts or ends with a variable | Start with "Hi {{1}}," and end with a fixed sentence |
| 2388019 | The account's template limit has been reached | Delete unused templates |

## 7. Validator finding codes

The script reports **errors** (likely rejection or a failed send), **warnings** (a risk to Utility, or a likely problem) and **notes** (context). In text mode, missing samples are a note (`samples_not_checked`). For JSON or Cloud API input, they're an error (`missing_sample`).

### Template level

| Code | Severity | Meaning and fix |
| --- | --- | --- |
| `name_format` / `name_missing` | error / note | Use lowercase letters, digits and underscores, up to 512 characters |
| `language_missing` / `language_code` | warning or note / warning | Declare `he`, `en_US` and so on. `iw` is not Meta's code; use `he`. |
| `category_value` / `category_missing` / `category_not_utility` | error / note / note | Category must be UTILITY, MARKETING or AUTHENTICATION |
| `mixed_variable_formats` | error | Positional and named variables in one template |
| `parameter_format_missing` / `parameter_format_mismatch` / `parameter_format_value` | warning / error / error | Named variables need `"parameter_format": "named"` |

### Header, body and footer

| Code | Severity | Meaning and fix |
| --- | --- | --- |
| `header_length` / `header_markdown` / `header_newline` / `header_empty` / `header_format` | error | A text header must be ≤ 60 characters, one line, with no `* _ ~` or backticks |
| `header_emoji` | warning | Emojis in a text header are commonly rejected [Vendor] |
| `media_header` | note | Attach a sample file when submitting |
| `too_many_variables` | error | Header allows 1 variable |
| `body_missing` / `body_length` | error | A body is required, up to 1,024 characters |
| `body_length_soft` | warning | Over 550 characters [Vendor] |
| `expanded_length` | warning | Over 1,024 characters with the sample values filled in |
| `leading_variable` / `trailing_variable` | error | Starts or ends with a variable (2388299) |
| `leading_variable_soft` / `trailing_variable_soft` | warning | Only punctuation sits before or after the variable; use fixed words |
| `non_sequential` | error | {{1}}, {{2}}, … with no gaps |
| `braces` / `variable_format` | error | Malformed braces, or special characters inside them |
| `named_variable_digits` | warning | Meta specifies lowercase letters and underscores for names |
| `repeated_variable` | warning | Use each variable once |
| `variable_density` | warning or note | Too few fixed words per variable (2388293 risk) |
| `adjacent_variables` | warning or note | Put fixed words between variables |
| `missing_sample` / `sample_count` / `samples_not_checked` | error / warning / note | Provide one realistic sample per variable |
| `weak_sample` / `sample_whitespace` | warning | The sample looks like a placeholder, or has line breaks or tabs |
| `no_variables` | note | Fine for essential notices; other Utility content should be user-specific |
| `footer_length` / `footer_variable` | error | A footer is ≤ 60 characters, with no variables |

### Buttons

| Code | Severity | Meaning and fix |
| --- | --- | --- |
| `too_many_buttons` / `button_type_limit` | error | More than 10 in total, or over a per-type limit |
| `button_grouping` | error | Group quick replies together |
| `button_label_missing` / `button_label_length` / `button_label_variable` | error | A label is required, ≤ 40 characters, with no variables |
| `button_label_long` | note | Over about 25 characters may be cut off |
| `url_missing` / `url_length` / `url_variables` / `url_variable_position` | error | URL ≤ 2,000 characters, with 1 variable at the end only |
| `url_missing_sample` / `url_sample_not_checked` | error / note | Give a full sample URL |
| `url_fully_dynamic` / `url_scheme` | warning | Keep your domain fixed, and use `https://` |
| `phone_missing` / `phone_format` / `phone_country_code` | error | Use international format (+972…) |
| `phone_trunk_zero` / `phone_length` | warning | Drop the 0 after +972; use 8–15 digits |
| `copy_code_missing_sample` / `copy_code_length` | error | Give an example code of ≤ 20 characters |
| `copy_code_button` / `commerce_button` | warning | Coupon or catalog buttons usually mean Marketing |
| `otp_button` | error | One-time-password buttons belong in Authentication templates |
| `see_all_options` / `desktop_visibility` / `button_not_checked` | note | Display caveats |

### Wording and hygiene

| Code | Severity | Meaning |
| --- | --- | --- |
| `wording_offer` | warning | An offer, discount or incentive. Mixed content is Marketing [Meta] |
| `wording_free_gift` | warning | "Free" or gift wording; context decides [Vendor] |
| `wording_urgency` | warning | Urgency or exclusivity [Vendor] |
| `wording_sales_cta` | warning | A persuasive call to action, including button-only terms such as Shop, Buy or לרכישה [Vendor] |
| `wording_learn_more` | warning | A "Learn more" prompt; prefer a specific action [Vendor] |
| `wording_upsell` | warning | Upsell, cross-sell or recommendations [Meta] |
| `wording_reengagement` | warning | Retargeting or "we miss you" [Meta] |
| `wording_renewal` | warning | A renewal push [Meta] |
| `wording_greeting` | warning | A greeting or relationship content with no transaction [Meta] |
| `wording_credit` | warning | Credit or compensation; an apology plus a credit is Marketing [Meta] |
| `apology_compensation` | warning | An apology together with a credit, voucher, gift card, points or a discount anywhere in the template. Meta's own example of this is Marketing; send the compensation as a separate Marketing template [Meta] |
| `wording_marketing_optout` | warning | A "stop promotions" option suggests a marketing message [Analysis] |
| `wording_advert_marker` | warning | The word "פרסומת" marks an advertisement under Israeli law [Analysis] |
| `wording_otp` | warning | One-time-passcode content belongs in Authentication [Meta] |
| `safety_advice` | note | Code wording appears only in safety advice ("never share your code"), which is fine in a security notice |
| `wording_sensitive` | warning | Asks for a full card, account or ID number, a password or a code [Meta] |
| `wording_threat` | warning | Threatening wording [Meta] |
| `generic_feedback` / `feedback_request` | warning / note | Feedback must name the specific order or interaction [Meta] |
| `url_shortener` / `url_in_body` | warning / note | Use your own domain; a URL button is clearer |
| `all_caps` / `repeated_punctuation` / `exclamation_marks` | warning or note | Shouting or excitement reads as promotion [Vendor] |
| `promotional_emoji` / `emoji_count` | warning or note | Celebration or sales emojis, or too many emojis [Vendor] |
| `blank_lines` | note | Keep the layout compact |
| `bidi_controls` / `invisible_characters` | warning | Remove invisible characters (often pasted with Hebrew) |
| `language_mismatch` | warning | The declared language doesn't match the script |
| `hebrew_starts_latin` | warning | Start a Hebrew body with a Hebrew word |
| `hebrew_glued_variable` | warning | A prefix letter is glued to a variable (`ב{{3}}`); use "בתאריך {{3}}" or "ב-{{3}}" |
| `hebrew_gendered` | note | A gendered or slash form; prefer plural, impersonal or noun forms |

The wording scan also covers variable names, sample values and button URLs, because reviewers read them as part of the template. Those findings name the place, for example `body variable {{credit}}` or `button 1 (URL 'View order') link`. Safety advice such as "never share your code" or "אין למסור את קוד האימות" doesn't count as asking for a code, unless a variable follows in the same sentence.

Wording findings are **signals**. The model applies the two-part test in `utility-rules.md` to decide the category.

## Official sources

- Template components: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components
- Template review: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-review
- Error codes: https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes
- Templates overview (parameter formats, limits): https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/overview
- Supported languages: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/supported-languages
