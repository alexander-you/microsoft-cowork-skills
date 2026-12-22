# Building WhatsApp Templates That Meta Classifies as Utility — Research Report v2.0

> **Version 2.0 · Last verified against Meta's official documentation: 22 December 2026**
>
> This is an upgraded edition of the original (v1) report. It is a practical, evidence-based playbook for designing WhatsApp Business Platform message templates so that Meta approves them, and keeps them, in the **Utility** category. Meta changes these rules every few months, so re-check anything you rely on against the official pages in [Sources](#sources).
>
> Provided **as-is**, for information only. It is not legal advice, not affiliated with or endorsed by Meta or WhatsApp, and not an official Microsoft product. No outcome is guaranteed: Meta alone decides a template's category. See the [Disclaimer](#disclaimer).

Every "trick" in this report is about **genuinely meeting Meta's definition**, not about disguising marketing as utility. Meta now detects disguised marketing and penalizes it automatically, sometimes across the whole business portfolio (§7.4).

---

## How to read this report

Each important claim carries an evidence label.

| Label | Meaning |
| --- | --- |
| **[Meta]** | Stated in Meta's official WhatsApp Business Platform documentation, checked on the date above. |
| **[Vendor]** | Reported by BSPs, vendors or practitioners. Plausible, but not confirmed in Meta's public docs. |
| **[Analysis]** | Our own inference from the sources. Treat it as judgment, not fact. |

### What changed in v2 (compared with v1)

| # | Area | v1 | v2 | Basis |
| --- | --- | --- | --- | --- |
| 1 | Evidence | Mixed official and vendor claims | Every key claim labeled [Meta], [Vendor] or [Analysis] | — |
| 2 | Button label length | 25 characters | **40 characters** maximum. Keeping labels to about 25 characters is still good practice for display. | [Meta] [^33] |
| 3 | "Remove exclamation marks" | Listed as a tactic | Downgraded to a **vendor heuristic**: Meta's own Utility examples include "Thank you!" and "Hooray!" What matters is promotional or persuasive intent, not punctuation. | [Meta] [^1] |
| 4 | Contamination words ("free", "learn more") | Automatic disqualifiers | **Strong risk signals; context decides.** Meta's own "essential" Utility examples include "free COVID-19 vaccine" and "click the button below to learn more" (privacy-policy update). | [Meta] [^1] |
| 5 | Variables at the start or end | "End on a full sentence" | Clarified. Error **2388299** is about the very first or last token. Meta's own examples end with "…{{date}}.", but ending on a fixed sentence remains the safer pattern. | [Meta] [^35] [^1] |
| 6 | Error codes | 2388040, 2388293 | Adds 2388299, 2388047/2388072/2388073, 132000, 132012, 132018, 2388019, 131064 and 132015 | [Meta] [^35] |
| 7 | Editing and limits | Partial | An approved template's category can't be edited. Approved templates can be edited 10 times per 30 days, or once per 24 hours. Each account can hold 250 templates, or 6,000 for a verified portfolio. | [Meta] [^40] [^7] |
| 8 | Cost example | India in INR (₹0.1150 vs ₹0.8631) | Official **USD rate card effective 1 Oct 2026**, including **Israel** ($0.0053 utility vs $0.0353 marketing), plus the published **1 Jan 2027** rate card | [Meta] [^38] |
| 9 | 1 Oct 2026 billing change | Mentioned | Confirmed: utility templates sent in an open customer service window are charged again, and service messages are charged after **1,000 free per business phone number per month** | [Meta] [^38] |
| 10 | Timeline | HTML widget | Plain Markdown table with official dates | [Meta] |
| 11 | Hebrew and Israel | Not covered | **New §14**: language code, RTL and variables, gender-neutral phrasing, Hebrew contamination lexicon, rewrites, copy-ready matrix and an Israeli anti-spam note | [Meta] [Analysis] |
| 12 | From research to tool | — | **New §16**: how this research maps to the Copilot Cowork skill in this repository | — |
| 13 | Cleanup | Embedded HTML/CSS, broken images | Removed. Meta links normalized, duplicate citation fixed, closing sales offer removed. | — |

---

## Executive summary

- **The whole game is one rule.** Meta approves a template as Utility only if it passes a **two-part test** [Meta] [^1] [Vendor] [^2]:
  1. It **must be non-promotional**, with no promotional or persuasive intent.
  2. It must **either** be **specific to or requested by the user** (their order, account, service or transaction) **or** be **essential or critical** to them (safety, outage, fraud or legal).
- **Meta reads the wording, not the label you pick.** Since **9 April 2025**, a template you submit as Utility that Meta judges promotional is **approved as Marketing**, not rejected, and billed at the marketing rate [Meta] [^1] [Vendor] [^3].
- **One contaminating element flips the whole template.** "Mixed content" and "unclear content" are explicitly Marketing [Meta] [^1]. Examples:
  - a single offer, discount, upsell or renewal push
  - a content-free line such as "Congratulations!" or a lone "{{1}}"
- **Cost is the reason it matters.** On Meta's USD rate card effective 1 Oct 2026, a delivered message to Israel costs **$0.0053 as Utility vs $0.0353 as Marketing (≈6.7×)**. Utility also earns volume-tier discounts; marketing does not [Meta] [^38].
- **Legitimate levers exist:**
  - Meta's pre-categorized **Template Library**
  - **splitting** mixed templates into two
  - **functional buttons**
  - correct **variables and samples**
  - neutral tone
  - clean **opt-in**

  [Meta] [^37] [^1] [Vendor] [^4] [^5]
- **Nothing here is a guarantee.** Meta does not publish its classification algorithm, and even a clean template can be approved as Marketing. That is what the **60-day review request** is for [Meta] [^1].

---

## 1. The three categories, and where Utility sits

Every template declares exactly one category: **Marketing**, **Utility** or **Authentication**. The category decides what content is allowed, how Meta reviews it and what each delivered message costs [Meta] [^7] [^1] [Vendor] [^6].

|  | Utility | Marketing | Authentication |
| --- | --- | --- | --- |
| **Job** | Follow up on the customer's own action or request, or deliver an essential notice | Awareness, sales, retargeting, app promotion, relationship-building | Verify identity with a one-time passcode |
| **Typical trigger** | An order, payment, booking, account event or safety issue | Your campaign calendar | A login or sign-up attempt |
| **Example** | "Your order 4821 has shipped" | "20% off this weekend" | "482913 is your verification code" |
| **Relative cost** | Low; volume tiers apply | Highest | Low; volume tiers apply |

**Marketing is the default bucket.** Meta says anything *mixed* (utility plus promotion) or *unclear* is Marketing [Meta] [^1].

**Authentication is exclusive.** Only authentication templates may deliver a one-time passcode. Since **1 December 2026**, a utility or marketing template that Meta determines should be Authentication is **rejected 1 day after notice**, with no review [Meta] [^1].

---

## 2. Meta's decision logic as a flowchart

The diagram below encodes Meta's classification logic from its categorization guide [Meta] [^1]. Run every draft through it before submitting.

```mermaid
flowchart TD
    A["Draft template"] --> B{"Delivers a one-time passcode or login code?"}
    B -->|Yes| AUTH["Authentication only"]
    B -->|No| C{"Any promotion, offer, discount, upsell, cross-sell, renewal push or persuasive call to action, anywhere including buttons?"}
    C -->|Yes| SPLIT["Marketing. Remove it, or split into two templates"]
    C -->|No| D{"Tied to this user's own order, account, booking or request, or essential such as safety, outage, fraud or legal?"}
    D -->|No| MKT["Marketing"]
    D -->|Yes| E{"Specific? Names the order, amount, date or event, not just a greeting or a lone variable"}
    E -->|No| MKT
    E -->|Yes| F{"Mechanics pass? Lengths, variables, samples, buttons, language"}
    F -->|No| FIX["Fix the mechanics, or it will be rejected"]
    F -->|Yes| UTIL["Utility candidate. Submit, and Meta decides"]
```

The diagram mirrors Meta's rules:

- One-time passcodes are Authentication only.
- Promotional or persuasive intent is Marketing.
- Messages that aren't anchored to the user's own transaction, and aren't essential, are Marketing.
- Vague content is Marketing.

The last node (mechanics) is not about category. It is about avoiding a plain rejection (§5) [Meta] [^1] [^34] [^35].

---

## 3. What genuinely qualifies as Utility (with Meta's own examples)

Meta groups everyday utility into **five objectives**. For order and account messages it adds a hard line: they "should not promote, recommend, upsell, or cross-sell products; include offers; or attempt to secure renewals" [Meta] [^1].

| Objective | What it covers | Meta example (verbatim or near-verbatim) |
| --- | --- | --- |
| **Opt-in management** | Confirming an opt-in collected elsewhere, or confirming an opt-out | "Thanks for confirming opt-in! You'll now receive notifications via WhatsApp." |
| **Order management** | Confirming, updating or cancelling an order with specific details | "Hooray! Your package from order {{order_number}} is on its way. Your tracking number is {{tracking_ID}} and expected delivery date is {{date}}." |
| **Account alerts or updates** | Time-sensitive information about a purchased or subscribed service | "Reminder: Your monthly payment for {{service}} will be billed on {{date}} to the {{card}} you have saved on file." |
| **Feedback surveys** | Feedback **tied to a specific order or interaction** | "You chatted with us {{online}} recently about order {{order_number}}. How was your experience? Click below to fill out a short survey." |
| **Continue a conversation** | Moving a chat the user asked for to WhatsApp | "Hi! I see you requested support via our {{online_chat}}. I am the virtual assistant on WhatsApp. How can I help?" |

**Feedback is the classic trap.** Meta: "Specificity of the order or interaction to which these relate is necessary. A general/generic survey or request for feedback will not be approved as utility." [Meta] [^1] (Vendors date this stricter reading to mid-2025 [Vendor] [^8].)

**"Continue a conversation" must be user-initiated.** Meta: these messages "should not be initiated without a user having requested the conversation to be moved to WhatsApp." [Meta] [^1]

### The "essential or critical" route

A message with no purchase behind it can still qualify, if it is non-promotional **and** matches one of Meta's essential use cases [Meta] [^1]:

| Category | Use cases |
| --- | --- |
| **Public safety** | Severe weather, crisis response |
| **Public service** | Health awareness, health emergency, voting registration, disbursements |
| **Public disruption** | System outages, operational disruptions |
| **Account or product protection** | Fraud awareness, product recalls, warranty alerts |
| **Legal and regulatory compliance** | Identity compliance, privacy disclosures |

Meta's fraud example, listed as Utility: *"We have detected an increase in {{ATM fraud}}. To protect your card ending in {{1234}}, please consider updating your PIN. Click below to see the step-by-step."* [Meta] [^1]

---

## 4. What disqualifies Utility: the "contamination" list

Meta's Marketing guidelines name five marketing objectives: awareness, sales, **retargeting**, app promotion and **building customer relationships**. Anything that serves them contaminates a utility template [Meta] [^1]. Turn.io distilled these into practical red flags [Vendor] [^4]:

- **Promotional words:** discount, offer, exclusive, limited, deal, save, free, special, promo code.
- **Persuasive calls to action:** "Shop now", "Buy now", "Explore", "Try now", "Get started", "Learn more".
- **Re-engagement intent:** "we miss you", cart abandonment, "when you're ready".
- **Mixed content:** any promotional element, *even a small one*, contaminates the whole template.
- **Relationship-building with no transaction:** birthday greetings, seasonal wishes, general appreciation.
- **Apology plus incentive:** apologizing *and* offering a credit or coupon is Marketing because of the incentive. This is Meta's own retargeting example: "We apologize for the delay… We have deposited a {{credit}} to your account" [Meta] [^1].

> **v2 nuance [Meta]:** treat these words as **risk signals, not automatic verdicts**. Meta's own *essential* Utility examples include "get your **free** COVID-19 vaccine" (public health) and "Please click the button below to **learn more**" (privacy-policy update) [^1]. What Meta judges is the *intent* of the message in context. A risky word with no commercial purpose can pass, and a neutral-sounding sentence that pushes a sale cannot.

**Retargeting is Marketing even when the user asked for it** [Meta] [^1]. Meta's own examples:

- cart reminders
- "Renew today to save"
- "Your loan application is pending… pick up where you left off"
- "We found a car that meets your saved search"

### Before → after rewrites (the surgical fix)

The most common reason a utility-intent template is classed Marketing is *one* element. Fix that element surgically [Vendor] [^5] [^4] [^2]:

| ❌ Before (Marketing) | ✅ After (Utility) | Why |
| --- | --- | --- |
| "Thanks for your order {{1}}! 🎉 Use code COMEBACK10 for 10% off next time." | "Hi {{1}}, your order {{2}} for {{3}} is confirmed. We'll message you when it ships." | The coupon makes it mixed content |
| "Order {{1}} is on its way! Our festive collection just landed — shop before it sells out." | "Hi {{1}}, order {{2}} is on its way with {{3}}. Expected delivery: {{4}}. Tap below to track it." | Product promotion and urgency removed |
| "Your plan expires on {{1}}! Renew now and keep saving." | "Hi {{1}}, your {{2}} plan ends on {{3}}. Your saved settings stay in your account after that date." | "Renew now" is an attempt to secure a renewal |
| "Sorry your package {{1}} is late. We've added a $5 credit!" | "Hi {{1}}, order {{2}} is delayed and should arrive by {{3}}. We're sorry for the wait. Reply to this message if you need help." | Apology plus credit is Marketing |
| "How are we doing? Tell us about your experience!" | "Hi {{1}}, how was the delivery of order {{2}} on {{3}}? Tap a button below to rate it." | A generic survey made order-specific |

**When a template genuinely needs both a promotion and a notice, you cannot word-fix it. Split it into two templates:**

- **Template A:** a pure Utility notification.
- **Template B:** a Marketing offer, sent separately and only to users who opted in to marketing [Vendor] [^4] [Analysis].

---

## 5. Structure and mechanics that keep a template in Utility

A Utility template has these components [Meta] [^9] [^33]:

- **header:** optional, at most 1; text, image, video, document or location
- **body:** required, exactly 1
- **footer:** optional, at most 1
- **buttons:** up to 10, in one buttons component; copy code, phone number, quick reply or URL

A utility template may also carry a call-permission-request component, which can't be combined with other interactive components.

### 5.1 Official limits

| Element | Official limit | Notes | Basis |
| --- | --- | --- | --- |
| Template name | ≤ 512 characters; lowercase letters, digits and underscores | The same name can exist in several languages | [Meta] [^7] |
| Text header | ≤ 60 characters; at most 1 parameter | "Do not use Markdown special characters in this component." | [Meta] [^33] |
| Body | ≤ 1,024 characters; supports multiple parameters | Exactly one body | [Meta] [^33] |
| Footer | ≤ 60 characters | No parameters | [Meta] [^33] |
| Buttons, total | ≤ 10 | Quick reply ≤ 10, URL ≤ 2, phone number ≤ 1, copy code ≤ 1 | [Meta] [^33] |
| Button label | ≤ **40** characters | Applies to quick reply, URL and phone buttons | [Meta] [^33] |
| URL button | URL ≤ 2,000 characters; at most 1 variable, **appended to the end** | Percent-encode special characters in the value at send time | [Meta] [^33] |
| Phone button | Include the country calling code; a leading "+" is optional | Israeli example: 03-1234567 becomes +97231234567 | [Meta] [^33] |
| Copy-code example | ≤ 20 characters | — | [Meta] [^33] |
| Templates per account | 250, or up to 6,000 for a verified business portfolio with an approved display name | — | [Meta] [^7] |

Over-length fields are refused at creation with **error 2388040**, which names the field [Meta] [^35] [Vendor] [^11].

### 5.2 The 550-character discrepancy

Meta's review page says body limits "vary by format and tag" and that emojis "may be limited", without publishing numbers [Meta] [^34]. That gap is where the widely cited **550-character / 10-emoji** figures come from:

- Vendors reported a 550-character body cap and a 10-emoji cap for Marketing and Utility on Cloud API and MM Lite API from **27 March 2025**. Some stacks enforce 512 characters for Utility [Vendor] [^13] [^10] [^12].
- Meta's components reference says **1,024** [Meta] [^33].

**Practical takeaway [Analysis]:** write Utility bodies **short and specific**, well under 550 characters and with few or no emojis. Brevity also helps classification: party emojis on an order update read as promotion.

### 5.3 Variables and samples (the biggest source of mechanical rejections)

Meta's review and error documentation reject templates that [Meta] [^34] [^35]:

- **start or end with a parameter** (error **2388299**)
- use **non-sequential** positional parameters, such as {{1}} followed by {{3}}
- have **too many parameters for their length** (error **2388293**; Meta doesn't publish the ratio)
- have **mismatched braces** or **special characters such as #, $ or % inside the braces**
- **omit a sample value** for any parameter (samples are required at creation)

**Parameter formats** [Meta] [^7]:

- **Positional** (the default): {{1}}, {{2}} and so on, in order starting at 1.
- **Named**: for example {{order_number}}, using lowercase letters and underscores. Names must be unique.
- **Don't mix the two** in one template. Declare `parameter_format` when you create it.

**Leading and trailing parameters.** Meta's own examples end with "…delivery date is {{date}}." [Meta] [^1]. A final punctuation mark after the variable is therefore not automatically fatal. Still, the safest pattern is to start with a fixed greeting ("Hi {{1}},") and end with a fixed sentence [Analysis].

**Specificity is half of Meta's test.** Use realistic samples ("Noa", "ORD-48213", "$129.90", "14 March 2027, 11:00") rather than "test" or "123". Reviewers see your samples [Vendor] [^5].

**Send-time errors [Meta] [^35]:**

- **132000**: the parameter count doesn't match the template.
- **132012**: a parameter value isn't in the expected format.
- **132018**: a parameter issue in the template (v23.0+).
- **132001**: the template doesn't exist in that language, or isn't approved.

Template Library templates also length-check parameter values at send time [Meta] [^37].

### 5.4 Buttons: keep them functional

Buttons are read as part of the template's intent. A neutral body with a **"Shop now"** button is still Marketing [Vendor] [^4] [^14]. Use **functional** labels such as *Track order*, *View invoice*, *Reschedule*, *Pay invoice*, *Secure account* and *Download receipt*.

Button mechanics [Meta] [^33]:

- **Group quick replies.** If you mix quick replies with other buttons, they must form two groups.
  - Valid: QR, QR · QR, QR, URL, Phone · URL, Phone, QR, QR.
  - Invalid: QR, URL, QR · URL, QR, URL.
  - Some BSP platforms are stricter than Meta, for example capping call-to-action buttons at 1 URL plus 1 phone [Vendor] [^15] [^16].
- **More than 3 buttons** show only 2, plus a "See all options" button.
- **Templates with 4 or more buttons**, or with a quick reply plus another button type, **can't be viewed on WhatsApp desktop**. Users are told to open the message on a phone.
- **A URL button may carry one variable, at the end of the URL only.** This fits links such as `…/track/{{1}}` [Meta] [^33] [Vendor] [^17] [^18].

### 5.5 Tone, language and content hygiene

| Area | ✅ Do | ❌ Don't | Basis |
| --- | --- | --- | --- |
| Tone | Polite, neutral, factual. An occasional "Thank you!" is fine (Meta's own examples use it). | Persuasive, urgent or celebratory copy ("Hurry!", "🎉🎉🎉") | [Meta] [^1] [Vendor] [^4] |
| Links | Your full, business-owned domain | URL shorteners (bit.ly and similar) and third-party domains | [Vendor] [^19] |
| Formatting | Clean sentences | ALL CAPS, repeated punctuation ("!!!", "???"), trailing blank lines | [Vendor] [^19] [^5] |
| Language | Declare the language code that matches the text | Tagging "English" while writing Hebrew | [Vendor] [^19] [^5] |
| Sensitive data | Show only the last 4 digits | Requesting full card, account or ID numbers, passwords or one-time passcodes | [Meta] [^34] |
| Threats | State facts and deadlines neutrally | "Pay now or we take legal action" | [Meta] [^34] |
| Duplicates | Make each template distinct | Re-submitting near-identical wording to an existing template | [Meta] [^34] |

Meta does **not translate** templates. Submit each language as its own version under the same name, with the matching language code [Meta] [^7] [^39].

---

## 6. Legitimate tactics, ranked by evidence strength

These are compliant ways to **improve accuracy and approval odds**. They are not ways to sneak marketing through.

1. **Start from Meta's Template Library** [Meta] [^37]. Its templates are **already categorized as Utility or Authentication**. Content is fixed, but parameters are adaptable. Choosing *Customize template* sends the result through normal review. Library templates exist for common cases:
   - order and shipping confirmations
   - delivery updates and failures
   - payment reminders
   - fraud alerts
   - returns

   This is the single most reliable path to Utility.
2. **One job per template** [Vendor] [^5]. A message that confirms, thanks, suggests and asks for a review is doing four jobs, and at least one of them is Marketing. One trigger, one template.
3. **Open with the event and close with fixed text** [Vendor] [^5] [Analysis]. "Your order 4821 has shipped" in the first words signals utility and also avoids the leading-parameter rule.
4. **Anchor the message with concrete details in variables** [Vendor] [^4]: order IDs, amounts, dates, booking numbers. A name-only "Hi {{1}}!" is not specific.
5. **Use functional buttons as the next step** [Vendor] [^5] [^14]: Track, Pay, Confirm, Reschedule. They also cut no-shows and "where is my order?" messages.
6. **Split mixed intents** into a Utility template and a separate Marketing template [Vendor] [^4].
7. **The button-to-service-message pattern** [Vendor] [^4]. Send an approved Utility template whose button opens the 24-hour customer service window. Then deliver richer content as a **free-form service message** inside that window.
   - Turn.io reports an A/B test in which this performed on par with sending the content as Marketing.
   - **v2 caveat [Meta] [^38]:** from **1 Oct 2026**, service messages are charged after the first 1,000 per business phone number per month, and so is the utility template itself. Re-check the economics.
   - The service message must still comply with policy. This is an engagement pattern, not a loophole.
8. **Tone it down** [Vendor] [^4]. Turn.io notes that dropping "!" and party emojis can tip a borderline template. **v2:** this is a heuristic, not a rule; Meta's own Utility examples use "!". Remove *excitement*, not punctuation for its own sake.
9. **Collect clean opt-in** (§8) [Meta] [^20]. Poor opt-in leads to blocks and low read rates. These drag quality down (§9) and invite scrutiny.

**Template-name myth [Analysis]:** the template **name** is an identifier (lowercase and underscores, ≤ 512 characters). There is no evidence that Meta classifies by name, so naming a template "utility_…" doesn't help. The content is what's judged [Meta] [^7] [^1].

---

## 7. How Meta reviews, recategorizes and enforces

### 7.1 Timeline of the rules

| Effective | Change | Basis |
| --- | --- | --- |
| 1 Jul 2024 | Recurring checks of **approved** templates; miscategorized ones are updated with advance notice | [Meta] [^1] |
| 1 Nov 2024 | Service messages become free (until 30 Sep 2026) | [Meta] [^38] |
| 9 Apr 2025 | A template submitted as Utility that should be Marketing is **approved as Marketing** (not rejected). The old `allow_category_change` behavior becomes the default. | [Meta] [^1] |
| 16 Apr 2025 | Businesses **warned** for abuse lose advance notice. Utility→Marketing changes then happen without notice. | [Meta] [^1] |
| 1 Jul 2025 | Per-message pricing. Utility templates sent in an open customer service window become free. Volume tiers for utility and authentication. | [Meta] [^38] |
| mid-2025 | Stricter reading of generic feedback surveys (the rule itself is in Meta's doc; the date comes from vendors) | [Vendor] [^8] |
| 1 Oct 2026 | Utility templates sent **in** an open customer service window are **charged again**. Service messages are charged after **1,000 free per business phone number per month**. 9 markets become standalone on the rate card. | [Meta] [^38] |
| 1 Dec 2026 | A utility or marketing template that should be **Authentication** is **rejected 1 day after notice** | [Meta] [^1] |
| 1 Jan 2027 | New rate cards take effect (for example, USD rates for India decrease) | [Meta] [^38] |

### 7.2 How review works

You choose a category. Meta **validates it against the content**, then reviews structure and policy [Meta] [^1] [^34]:

- **Statuses:** `APPROVED`, `PENDING` or `REJECTED`. A category mismatch is reported as `INCORRECT_CATEGORY`.
- **Timing:** a decision can take up to 24 hours [Meta] [^34]. Vendors report that many templates are decided within minutes [Vendor] [^21].
- **Editing:**
  - You **cannot edit the category of an approved template** [Meta] [^40]. Create a new template, or request a review.
  - Approved templates can be edited **up to 10 times in 30 days, or once in 24 hours**. Rejected or paused templates can be edited without limit.
  - An edit replaces all components [Meta] [^40].

### 7.3 Requesting a category review (appeal)

- **Where:** WhatsApp Manager → Business Support Home → Template Category Updates → Request Review [Meta] [^1] [Vendor] [^22].
- **When:** up to **60 days** from the creation date (for a template approved as submitted) or from the date the category was updated [Meta] [^1] [Vendor] [^3].
- **Outcomes:** *In review*, *Reversed* or *Unchanged* [Meta] [^1].
- **Monitoring:**
  - Call `GET /<WABA_ID>/message_templates?fields=name,status,category,correct_category` [Meta] [^1].
  - Subscribe to the `template_category_update`, `message_template_status_update` and `message_template_quality_update` webhooks.
  - Subscribe to `account_update` for violation types such as `UTILITY_TEMPLATE_ABUSE` [Meta] [^1].

### 7.4 Enforcement ladder for misuse (the real risk of gaming the system)

Meta applies **escalating penalties** to businesses that consistently put Marketing content in Utility templates [Meta] [^1] [Vendor] [^23] [^24]:

| Level | What happens | Duration |
| --- | --- | --- |
| **Warning** | Written warning. Afterwards, Utility→Marketing changes are **instant, with no notice**. | Ongoing |
| **Rate limiting** | Utility volume is capped in a rolling 24-hour window. Excess messages fail with **error 131064**. | At least 7 days |
| **Utility restriction** | All approved utility templates become Marketing; new utility creation and reviews are disabled | 7 days (30 for repeat offenders) |
| **Portfolio-level restriction** | The same restriction applies across **all** Messaging accounts in the business portfolio | 30 days |

**A clean utility library is far cheaper than a restricted one** [Analysis].

---

## 8. Opt-in (required even for Utility)

Under the **WhatsApp Business Messaging Policy**, you must obtain opt-in **before** messaging anyone, and this applies to Utility too [Meta] [^20]. Opt-in can be **general**, not WhatsApp-specific, as long as you [Meta] [^20] [Vendor] [^25]:

- clearly state that the person is opting in to receive messages from you,
- clearly name your business, and
- comply with applicable law.

**Accepted methods** [Meta] [^20]:

- a website or checkout checkbox
- SMS
- IVR (phone)
- in person or on paper

**Practice tips:**

- Collect consent **by message type**, for example order updates separately from offers, and make opting out easy [Meta] [^20]. Customers can then keep transactional updates while turning off promotions, which protects your quality rating.
- Simply **displaying a WhatsApp number is not opt-in** [Vendor] [^26].

---

## 9. After approval: quality rating, pacing and pausing

- **Quality rating** [Meta] [^27] [Vendor] [^28]:
  - Ratings are `GREEN` (high), `YELLOW` (medium), `RED` (low) or `UNKNOWN` (pending).
  - They come from customer feedback, such as **blocks and reports**, and from engagement signals such as read rates. A template people merely *ignore* can slide.
- **Pausing** [Meta] [^36] [Vendor] [^29]:
  - A template that drops to RED is paused for **3 hours** the first time, **6 hours** the second time and **disabled** the third time.
  - You can unpause it in WhatsApp Manager or with `POST /<TEMPLATE_ID>/unpause`.
  - Editing a paused template sends it back to review.
  - Sending a paused template fails with error **132015**.
- **Pacing** [Meta] [^30]:
  - Pacing applies to Marketing and Utility. Newly created or unpaused templates, or templates that aren't GREEN, can be throttled while Meta gathers early feedback. Held messages report `held_for_quality_assessment`.
  - **Utility is paced only if you have had a utility template paused, and then for 7 days.**

**Lesson:** send only the messages people actually expect.

---

## 10. Why this pays off: the cost picture

Meta charges **per delivered message**, by category and by the recipient's market (country calling code). It charges the category that applies **at send time**, so category drift costs you on *every* message [Meta] [^38].

**Official USD list rates per delivered message, effective 1 Oct 2026 (selected markets)** [Meta] [^38]:

| Market | Marketing | Utility | Authentication | Service* | Marketing ÷ Utility |
| --- | --- | --- | --- | --- | --- |
| **Israel** | 0.0353 | 0.0053 | 0.0053 | 0.0053 | ≈ 6.7× |
| India | 0.0118 | 0.0014 | 0.0014 (international 0.0304) | 0.0014 | ≈ 8.4× |
| North America | 0.025 | 0.0034 | 0.0034 | 0.0034 | ≈ 7.4× |
| United Kingdom | 0.0635 | 0.022 | 0.022 | 0.022 | ≈ 2.9× |
| Germany | 0.1365 | 0.055 | 0.055 | 0.055 | ≈ 2.5× |
| Brazil | 0.0625 | 0.0068 | 0.0068 | 0.0068 | ≈ 9.2× |

\*Service messages are charged only after the first 1,000 per business phone number per month [Meta] [^38].

**Worked example [Analysis].** 10,000 order updates a month to Israeli numbers cost about **$53 as Utility and $353 as Marketing**. That's before volume tiers; Israel's utility tier discounts start above 100,000 messages a month [Meta] [^38].

**Rate notes:**

- **1 Jan 2027 rate card** [Meta] [^38]: Meta has published new USD rates. India falls to $0.009 marketing and $0.0012 utility (≈7.5×). Israel, North America, the UK, Germany and Brazil are unchanged in the USD card.
- **Free entry point window:** messages sent within a free entry point window (opened by a click-to-WhatsApp ad, for up to 7 days) aren't charged, except for Meta Business Agent messages [Meta] [^38].
- Rates change only on scheduled dates (1 Jan, 1 Apr, 1 Jul and 1 Oct). Always check Meta's current rate card.

---

## 11. Copy-ready Utility template matrix (English)

Adapt the wording to your business. Meta decides at review, so no example is *guaranteed* [Vendor] [^5] [^31] [^32] [Analysis].

| Use case | Body (positional variables) | Suggested buttons |
| --- | --- | --- |
| Order confirmed | "Hi {{1}}, your order {{2}} for {{3}} is confirmed. We'll send tracking details once it ships." | — |
| Cash-on-delivery confirmation | "Hi {{1}}, you placed cash-on-delivery order {{2}} for {{3}}. Please confirm below so we can ship it." | Confirm order · Cancel order (quick reply) |
| Shipped | "Hi {{1}}, order {{2}} has shipped with {{3}}. Expected delivery: {{4}}. Tap below to track it." | Track order (URL) |
| Delivery failed | "Hi {{1}}, we couldn't deliver order {{2}} today because {{3}}. Please choose a new delivery slot below." | Choose a slot (URL) |
| Payment received | "Hi {{1}}, we received your payment of {{2}} for invoice {{3}}. Your receipt is attached." | Document header |
| Payment reminder | "Hi {{1}}, a reminder that {{2}} for {{3}} is due on {{4}}. If you've already paid, no action is needed." | Pay invoice (URL) |
| Appointment reminder | "Hi {{1}}, this is a reminder of your {{2}} appointment on {{3}} at {{4}}. Please confirm or reschedule below." | Confirm · Reschedule (quick reply) |
| New sign-in alert | "Hi {{1}}, there was a new sign-in to your account on {{2}} from {{3}}. If this wasn't you, please secure your account below." | Secure account (URL) |
| Auto-debit notice | "Hi {{1}}, a payment of {{2}} will be charged on {{3}} for your {{4}} plan. No action is needed if your details are current." | — |
| Support ticket update | "Hi {{1}}, we've logged your request as ticket {{2}}. Our team will reply by {{3}}. You can add details by replying to this message." | — |
| Order-specific survey | "Hi {{1}}, order {{2}} was delivered on {{3}}. How was the delivery? Tap a button below to rate it." | Good · Okay · Poor (quick reply) |
| Fraud alert (essential) | "Hi {{1}}, we detected unusual activity on your card ending in {{2}}. Please review the steps below to secure it." | View steps (URL) |

---

## 12. Pre-submission checklist

- [ ] It follows a **specific user action or request**, or it is an **essential** notice (§3).
- [ ] It has **one job** only.
- [ ] The **first line states the event**. No "Greetings from…".
- [ ] Names, numbers, amounts and dates are **variables with realistic samples**.
- [ ] There are **zero** offers, discounts, recommendations, upsells, cross-sells or renewal pushes **anywhere, including buttons**.
- [ ] Buttons are **functional** (Track, Pay, Confirm, Reschedule, Download), have labels of at most 40 characters, and quick replies are grouped.
- [ ] The body **starts and ends with fixed text**. Variables are sequential, with no special characters inside the braces and not too many for the length.
- [ ] It uses few or no **emojis** and stays within the limits: header ≤ 60, body ≤ 1,024 (aim under 550), footer ≤ 60.
- [ ] The **language code matches** the text, and links use **your own domain** (no shorteners).
- [ ] It does **not** request full card, account or ID numbers, passwords or one-time passcodes.
- [ ] Everyone receiving it has **opted in**.
- [ ] After approval, you **checked the category Meta actually assigned**. That category is what you're billed for.

---

## 13. Grey areas and where Meta exercises judgment

| Message | Likely category | Note | Basis |
| --- | --- | --- | --- |
| Abandoned-cart reminder | **Marketing** | Retargeting, even if the user requested it | [Meta] [^1] |
| "Renew today" subscription message | **Marketing** | An attempt to secure a renewal | [Meta] [^1] |
| Neutral plan-ending or top-up notice | **Utility** | Meta's own example: "Remember to top up your account by {{date}} to avoid disruptions." | [Meta] [^1] |
| Delay apology **with** a credit or coupon | **Marketing** | Meta's own retargeting example | [Meta] [^1] |
| Refund processed for a returned item | **Utility** | Meta's own order-management example; the money is owed, not an incentive | [Meta] [^1] |
| Order-specific feedback survey | **Utility** | Only if it is specific and has no promotion | [Meta] [^1] |
| Generic "tell us about your experience" | **Marketing** | Generic surveys are excluded from Utility | [Meta] [^1] |
| "Your loan application is pending, pick up where you left off" | **Marketing** | Meta lists it under retargeting | [Meta] [^1] |
| Plain price or terms-change notice | **Likely Utility** | No explicit Meta example; keep it free of offers | [Vendor] [^5] |
| Back-in-stock alert | **Plan for Marketing** | It exists to drive a sale, even with opt-in | [Vendor] [^5] [Analysis] |
| "Continue on WhatsApp" | **Utility only if the user asked** | Must not be sent unprompted | [Meta] [^1] |
| Introducing a new virtual assistant | **Marketing** | Meta lists it under relationship-building | [Meta] [^1] |

Meta does **not publish its review algorithm**, so even a clean template can occasionally be approved as Marketing. That is exactly what the **60-day review request** is for [Meta] [^1].

---

## 14. Hebrew and Israel localization (new in v2)

The guidance in this section applies the rules above to Hebrew. Unless a line is labeled otherwise, it is **[Analysis]**: practical guidance, not something Meta states.

### 14.1 Language code and one template per language

- **The Hebrew language code is `he`** [Meta] [^39]. Each language is a separate version under the same template name [Meta] [^7].
- Meta **does not translate** text, so a Hebrew version must be written, and reviewed, as Hebrew.
- Declare `he` when the running text is Hebrew, even if the message contains English brand names, order IDs or URLs.
- Declaring `en`/`en_US` while writing Hebrew is a common rejection reason [Vendor] [^19].

### 14.2 RTL text with {{n}} variables

- **Paragraph direction follows the first strong character.** Under the Unicode Bidirectional Algorithm, a paragraph's direction is set by its first strong-direction character [^48].
  - A body that starts with a Latin brand name or "Hi" may render left-to-right on some clients.
  - Start Hebrew bodies with a Hebrew word ("שלום {{1}}," rather than "Hi {{1}},").
- **Don't attach Hebrew prefix letters directly to a variable.** Prefixes such as ב, ל, מ, ה, ו, ש and כ produce strings like "ב{{3}}".
  - They read awkwardly and can render oddly when the value is Latin or numeric.
  - Put a noun before the variable ("בתאריך {{3}}", "בשעה {{4}}", "בסניף {{5}}") or use a maqaf ("ב-{{3}}").
- **Keep numbers, IDs, amounts and dates inside variables** and surround them with Hebrew words. End the body with a fixed Hebrew sentence and a period.
- **Strip invisible directional characters** that sometimes come in when text is pasted from word processors:
  - U+200E LRM and U+200F RLM
  - U+202A–U+202E (embeddings and overrides)
  - U+2066–U+2069 (isolates)

  Reviewers can't see them, they make debugging harder, and they can end up next to or inside parameter values.

### 14.3 Gender-neutral phrasing

Hebrew verbs and adjectives are gendered. A utility template goes to everyone, so write in forms that address everyone:

| Technique | Instead of | Use |
| --- | --- | --- |
| Plural imperative | "לחץ על הכפתור" (masculine singular) | "לחצו על הכפתור" |
| Impersonal construction | "תוכל לעקוב" | "ניתן לעקוב" / "אפשר לעקוב" / "יש לאשר" |
| Noun-based button labels | "עקוב אחרי המשלוח" | "מעקב משלוח", "צפייה בחשבונית", "תשלום חשבונית", "שינוי מועד", "אישור הגעה" |
| Forms spelled the same in both genders (without vowel points) | — | "הזמנת", "ביצעת", "שלך", "אליך", "חשבונך" |
| Avoid slash forms in buttons | "לחץ/י" | Use a noun or plural form (slashes clutter buttons) |

### 14.4 Formats for Israeli audiences

| Item | Recommended | Sample value |
| --- | --- | --- |
| Currency | Put the amount **and** the ₪ sign inside the variable value; don't hard-code ₪ next to {{n}} | "₪1,299.90" |
| Dates | DD/MM/YYYY or a written date | "14/03/2027", "14 במרץ 2027" |
| Times | 24-hour clock | "14:30" |
| Phone button | International format with +972 [Meta] [^33] | "+97231234567" (not "03-1234567") |
| Names | Realistic Israeli names | "נועה", "יוסי כהן" |
| Order and tracking IDs | Realistic formats | "IL-48213", "RR123456789IL" |

### 14.5 Hebrew contamination lexicon

Like the English list, these are **risk signals**, not automatic verdicts. Context decides. If any of them appears, ask: *does this push a sale, an upgrade, a renewal or re-engagement?*

| Hebrew | Meaning | Why it's risky |
| --- | --- | --- |
| מבצע, סייל | sale / promotion | Promotional |
| הנחה, % הנחה | discount | An offer |
| קופון, קוד קופון, קוד הנחה | coupon / discount code | An offer |
| בלעדי, בלעדית | exclusive | Persuasive |
| רק היום, לזמן מוגבל, עד גמר המלאי | today only / limited time / while stocks last | Urgency |
| מהרו, אל תפספסו, אל תחמיצו | hurry / don't miss out | Urgent call to action |
| חינם, בחינם, מתנה | free / gift | An offer (but see the "free vaccine" nuance in §4) |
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
| פרסומת | "advertisement" (the Israeli legal marker) | If the message needs this word under Israeli law, it is Marketing by definition (§14.9) |

### 14.6 Hebrew before → after rewrites

| ❌ Before (Marketing) | ✅ After (Utility) | Why |
| --- | --- | --- |
| "תודה על ההזמנה! 🎉 קבלו 10% הנחה בקנייה הבאה עם הקוד SAVE10" | "שלום {{1}}, ההזמנה {{2}} התקבלה ואושרה. נעדכן כאן כשהיא תצא למשלוח." | The coupon makes it mixed content |
| "ההזמנה שלך בדרך! בינתיים, הקולקציה החדשה כבר באתר — מהרו לפני שייגמר" | "שלום {{1}}, הזמנה {{2}} נמסרה לחברת השילוח {{3}}. מועד מסירה משוער: {{4}}. אפשר לעקוב אחרי המשלוח בכפתור למטה." | Promotion and urgency removed |
| "המנוי שלך מסתיים ב-{{1}}! חדשו עכשיו ותמשיכו ליהנות מהמחיר המיוחד" | "שלום {{1}}, המנוי {{2}} יסתיים בתאריך {{3}}. ההגדרות והנתונים בחשבון יישמרו גם לאחר מועד זה." | The renewal push removed |
| "מתנצלים על העיכוב! הוספנו לך זיכוי של 20 ₪ לקנייה הבאה" | "שלום {{1}}, חל עיכוב במשלוח הזמנה {{2}}. מועד המסירה המעודכן: {{3}}. אנו מתנצלים על העיכוב. לשאלות אפשר להשיב להודעה זו." | Apology plus credit is Marketing |
| "איך היה? נשמח לשמוע מה דעתך עלינו!" | "שלום {{1}}, הזמנה {{2}} נמסרה בתאריך {{3}}. איך הייתה חוויית המסירה? אפשר לדרג בכפתורים למטה." | A generic survey made order-specific |
| "שלום {{1}}, התור שלך מחר. מוזמנים לנצל 15% הנחה על טיפולים נוספים!" | "שלום {{1}}, זוהי תזכורת לתור שנקבע עבורך: {{2}} בתאריך {{3}} בשעה {{4}}, בסניף {{5}}. לשינוי או לביטול המועד אפשר להשתמש בכפתורים למטה." | The cross-sell removed; prefix letters aren't glued to variables |

### 14.7 Copy-ready Utility template matrix (Hebrew)

All bodies start and end with fixed text, use sequential positional variables and gender-neutral phrasing, and declare the language as `he`.

| Use case | Body | Suggested buttons |
| --- | --- | --- |
| אישור הזמנה | "שלום {{1}}, ההזמנה {{2}} בסך {{3}} התקבלה ואושרה. נשלח עדכון עם פרטי המעקב כשהיא תצא למשלוח." | — |
| יציאה למשלוח | "שלום {{1}}, הזמנה {{2}} יצאה למשלוח עם {{3}}. מועד מסירה משוער: {{4}}. אפשר לעקוב אחרי המשלוח בכפתור למטה." | מעקב משלוח (URL) |
| מסירה שלא הצליחה | "שלום {{1}}, לא הצלחנו למסור היום את הזמנה {{2}}. הסיבה: {{3}}. אפשר לבחור מועד מסירה חדש בכפתור למטה." | בחירת מועד (URL) |
| אישור תשלום | "שלום {{1}}, התקבל תשלום בסך {{2}} עבור חשבונית {{3}}. הקבלה מצורפת להודעה זו." | Document header |
| תזכורת תשלום | "שלום {{1}}, תזכורת: התשלום בסך {{2}} עבור {{3}} יגיע למועד הפירעון בתאריך {{4}}. אם התשלום כבר בוצע, אין צורך לעשות דבר." | תשלום חשבונית (URL) |
| תזכורת לתור | "שלום {{1}}, זוהי תזכורת לתור שנקבע עבורך: {{2}} בתאריך {{3}} בשעה {{4}}. אפשר לאשר הגעה או לשנות את המועד בכפתורים למטה." | אישור הגעה · שינוי מועד (quick reply) |
| התראת כניסה לחשבון | "שלום {{1}}, זוהתה כניסה חדשה לחשבון בתאריך {{2}} ממכשיר {{3}}. אם הכניסה לא בוצעה על ידך, יש לאבטח את החשבון בכפתור למטה." | אבטחת החשבון (URL) |
| הודעה על חיוב קרוב | "שלום {{1}}, סכום של {{2}} יחויב בתאריך {{3}} עבור המסלול {{4}}. אם פרטי התשלום עדכניים, אין צורך לעשות דבר." | — |
| עדכון פנייה | "שלום {{1}}, הפנייה נרשמה אצלנו במספר {{2}}. נחזור אליך עד {{3}}. אפשר להוסיף פרטים בתשובה להודעה זו." | — |
| סקר על הזמנה מסוימת | "שלום {{1}}, הזמנה {{2}} נמסרה בתאריך {{3}}. איך הייתה חוויית המסירה? אפשר לדרג בכפתורים למטה." | טובה · סבירה · לא טובה (quick reply) |
| התראת הונאה (essential) | "שלום {{1}}, זוהתה פעילות חריגה בכרטיס המסתיים בספרות {{2}}. הצעדים לאבטחת הכרטיס זמינים בכפתור למטה." | אבטחת הכרטיס (URL) |
| עדכון מדיניות פרטיות (legal) | "עדכנו את מדיניות הפרטיות שלנו בתאריך {{1}}. פרטי השינויים זמינים בכפתור למטה." | מדיניות הפרטיות (URL) |

### 14.8 Israel on Meta's rate card

- **Israel is a named market** on Meta's rate card (country calling code 972) [Meta] [^38]:
  - $0.0053 per delivered utility message vs $0.0353 for marketing (1 Oct 2026 USD card).
  - The rates are unchanged in the 1 Jan 2027 USD card.
  - Utility volume tiers start above 100,000 messages a month.
- **The shekel (ILS) is not one of Meta's billing currencies.** Check which currency your account is billed in [Meta] [^38].

### 14.9 Israeli anti-spam law note (not legal advice)

**Section 30A** of Israel's Communications (Telecommunications and Broadcasting) Law, 1982, known as the **"Spam Law"** (חוק הספאם), restricts **advertisements** (דבר פרסומת) sent by electronic message or SMS without the recipient's **prior explicit consent**, with narrow exceptions [Vendor] [^46] [^47]:

- An advertisement must be marked with the word **"פרסומת"** at the start.
- It must identify the sender and give a way to refuse future messages.
- Courts may award statutory damages of **up to ₪1,000 per message**, without proof of damage.
- Israeli practitioners recommend treating WhatsApp the same way.

**What this means here [Analysis]:**

- Genuine utility messages, which are transactional, specific and non-promotional, are generally not "advertisements". That is one more reason to keep them clean.
- A "utility" template with a promotional add-on is Marketing to Meta, and **may also be an advertisement under Israeli law**.
- Consult an Israeli lawyer for your specific case.

---

## 15. Recommended operating method (graded by evidence strength)

1. **Strongly evidenced:**
   - Build from the **Template Library**.
   - Run every draft through the two-part test and the contamination list.
   - Give each template one job and functional buttons.
   - Put specifics in variables with honest samples.

   [Meta] [^1] [^37] [Vendor] [^4] [^5]
2. **Well evidenced:**
   - Keep bodies short with few emojis.
   - Use the correct language code and links on your own domain.
   - Collect clean opt-in by message type.
   - Monitor the quality rating and act at YELLOW, not RED.

   [Meta] [^20] [^27] [Vendor] [^13]
3. **Practitioner tactics (use carefully):**
   - Split mixed templates.
   - Use the button-to-service-message pattern, re-checking the economics after 1 Oct 2026.
   - Tone down excitement.

   [Vendor] [^4]
4. **Governance:**
   - Audit the whole library when one template drifts.
   - Subscribe to the category, status and quality webhooks.
   - Request reviews within 60 days.
   - Never reuse an old promotional list as a "utility" audience.

   [Meta] [^1] [Vendor] [^23]
5. **Localization:**
   - Write each language natively under its own language code.
   - For Hebrew, follow §14 (gender-neutral, RTL-safe, ₪ inside values, +972 phones).

   [Meta] [^39] [Analysis]

---

## 16. From research to tool: the Copilot Cowork skill

This repository turns the research into a **Microsoft 365 Copilot Cowork skill** (`skills/whatsapp-utility-template/`). The skill has two modes:

- **Check / fix:** you paste a template; it predicts the likely category, flags each problem and proposes a surgical fix or a split.
- **Draft:** you describe the trigger; it writes a Utility-ready template with variables, samples and functional buttons.

The design splits the work by kind:

| Research content | Skill component | Kind of check |
| --- | --- | --- |
| §2–§4, §13: the two-part test, contamination, grey areas, when to split | `SKILL.md` workflow and `references/utility-rules.md` | **Judgment**, done by the model |
| §5: limits, variables, buttons, URLs, emojis, language | `scripts/validate_template.py` and `references/component-limits.md` | **Mechanical**, done by a deterministic script (standard-library Python, no network) |
| §11, §14: matrices, Hebrew guide, lexicon | `references/examples.md` and `references/hebrew-guide.md` | Patterns to adapt |
| Output, API payload | `references/output-format.md` | Format |
| Disclaimers | `DISCLAIMER.md` and `LICENSE.txt` inside the ZIP, and a closing line in every answer | Guardrail |

**Packaging facts used [Microsoft] [^41] [^42] [^43] [^44] [^45]:**

- **SKILL.md front matter:**
  - `name`: 1–64 characters, lowercase letters, digits and hyphens, matching the folder name.
  - `description`: 1–1,024 characters, including trigger phrases.
  - Keep SKILL.md under 20,000 characters.
- **Upload format:** a ZIP with SKILL.md **at the root** and no enclosing folder.
  - In Cowork, open **Plugins** and select **Add** (or the arrow next to it) > **Upload** [^43] [^44].
  - An upload archive can be up to 10 MB compressed and 50 MB uncompressed, with up to 100 files [^43].
- **Scripts:** they run without network access, using only preinstalled packages.
- **Cowork limits:** custom skills aren't supported on mobile, and a skill can have up to 20 companion files, 10 MB in total [^44].

**The skill doesn't need internet access, never submits anything to Meta, and can't guarantee Meta's decision.** Its output is copy-ready text for you to review.

---

## Bottom line

The reliable path to a Utility classification is not a clever hack. It is **writing messages that are unmistakably about the customer's own transaction, in neutral language, with specifics in variables, functional buttons and nothing that sells.** Do that, lean on Meta's pre-categorized Template Library, split anything promotional into a separate marketing template, and keep opt-in and quality clean. Your utility library will then stay cheaper, approve faster and keep Meta's trust [Meta] [^1] [Vendor] [^5] [^4].

---

## Disclaimer

This report is provided **"as is"**, without warranty of any kind, for general information only:

- It is **not legal advice**.
- It does **not guarantee** that Meta will approve any template or classify it as Utility. Meta alone makes that decision, and its rules and prices change frequently.
- Always verify against Meta's official documentation before acting.
- You are responsible for complying with the WhatsApp Business policies, opt-in requirements and applicable law.
- This is an independent community project. It is **not affiliated with, endorsed by or sponsored by Meta Platforms, Inc. or WhatsApp LLC**, and it is **not an official Microsoft product** or supported by Microsoft.
- WhatsApp and Meta are trademarks of Meta Platforms, Inc. Microsoft, Microsoft 365 and Copilot are trademarks of the Microsoft group of companies. All other trademarks belong to their owners.

See [DISCLAIMER.md](../DISCLAIMER.md) for the full text.

---

## Sources

**Meta (official) and Microsoft (official)** sources are numbered [^1], [^7], [^9], [^20], [^27], [^30] and [^33]–[^45]. The others are vendor or practitioner sources. v1 footnote numbers are preserved, and links to Meta pages were normalized to their human-readable URLs.

[^1]: Meta — Template categorization: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization

[^2]: Watsberry — WhatsApp Utility Template Guidelines 2026, With Rewrites: https://www.watsberry.com/resources/whatsapp-utility-template-guidelines

[^3]: Wati Help Center — Understanding Meta's Latest Updates on Template Approval: https://support.wati.io/en/articles/12320234-understanding-meta-s-latest-updates-on-template-approval

[^4]: Turn.io — How to Get Your WhatsApp Template Reclassified from Marketing to Utility: https://learn.turn.io/l/en/article/hih36ejoqy-how-to-get-your-whats-app-template-reclassified-from-marketing-to-utility

[^5]: ChatMitra — WhatsApp Utility Templates: How to Write Them (24 Examples): https://chatmitra.com/blog/whatsapp-utility-templates/

[^6]: AiSensy — WhatsApp Utility vs Marketing Template Messages: https://aisensy.com/whatsapp-utility-vs-marketing-template-messages

[^7]: Meta — Templates overview (parameter formats, template limits, languages): https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/overview

[^8]: Sanuker — WhatsApp Template Categories Guide 2025: https://sanuker.com/guideline-to-whatsapp-template-message-categories/

[^9]: Meta — Utility templates: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/utility-templates/utility-templates

[^10]: Wati — WhatsApp Template Character Limits: Every Component: https://www.wati.io/en/blog/whatsapp-template-message-character-limit/

[^11]: Infiq — WhatsApp Template Character Limits for Every Field: https://www.infiq.in/glossary/template-character-limits

[^12]: WabaCRM — WhatsApp Marketing Template Limit: 550 or 1,024 Characters?: https://wabacrm.com/blog/whatsapp-template-character-limit-2388040

[^13]: Karix — Latest Updates by Meta on the WhatsApp Business Platform: https://www.karix.com/blogs/latest-updates-by-meta-on-the-whatsapp-business-platform

[^14]: eGrow Help Center — WhatsApp Template Category Guide: How to Keep Your Templates in the "Utility" Category: https://help.egrow.com/en/article/whatsapp-template-category-guide-how-to-keep-your-templates-in-the-utility-category

[^15]: MyOperator — What types of buttons can I add to a WhatsApp template?: https://support.myoperator.com/portal/en/kb/articles/what-types-of-buttons-can-i-add-to-a-whatsapp-template-22-9-2025

[^16]: Clickatell — Use interactive buttons in message templates: https://guides.clickatell.com/whatsapp-channel/channel-capabilities/whatsapp-message-templates/use-interactive-buttons-in-message-templates

[^17]: Pingovo — WhatsApp template buttons (quick reply, URL, call): https://pingovo.com/blog/whatsapp-template-buttons-quick-reply-url-call

[^18]: Fast2SMS — WhatsApp Template Buttons: Types and Limits: https://www.fast2sms.com/help/whatsapp-template-buttons-guide/

[^19]: MyOperator — WhatsApp template message guidelines: https://support.myoperator.com/portal/en/kb/articles/whatsapp-template-message-guidelines-23-9-2025

[^20]: Meta — Getting opt-in for WhatsApp: https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in

[^21]: theautomate.ai — How Long Does WhatsApp Template Approval Take?: https://theautomate.ai/blog/whatsapp-template-approval-time/

[^22]: Qiscus Help Center — How to Appeal a WhatsApp Template Category: https://support.qiscus.com/hc/en-us/articles/1747210550039-How-to-Appeal-a-WhatsApp-Template-Category

[^23]: DoubleTick Docs — Understanding template category misuse rules: https://learn.doubletick.io/templates/understanding-the-restrictions-on-misuse-of-template-categorization

[^24]: Exotel — WhatsApp Template Re-Categorization Updates: https://docs.exotel.com/messaging-apis/whatsapp-template-re-categorization-updates-what-you-need-to-know

[^25]: wutt.net — WhatsApp opt-in guide: https://wutt.net/guides/whatsapp-opt-in

[^26]: Infobip — WhatsApp user opt-ins: https://www.infobip.com/docs/whatsapp/compliance/user-opt-ins

[^27]: Meta — Template quality: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-quality

[^28]: Messago — WhatsApp quality rating: green, yellow and red explained: https://messago.xylm.ai/guides/whatsapp-quality-rating

[^29]: AWS — Understanding a template's status and quality rating in WhatsApp: https://docs.aws.amazon.com/social-messaging/latest/userguide/managing-templates_status.html

[^30]: Meta — Template pacing: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-pacing

[^31]: TheTechPad — WhatsApp Utility Templates: 15+ Copy-Paste Examples (2026): https://thetechpad.com/blog/whatsapp-utility-templates-examples-2026/

[^32]: Emovur — 25 WhatsApp Order & Utility Message Templates to Copy: https://emovur.com/blog/whatsapp-business-api/25-whatsapp-order-utility-message-examples

[^33]: Meta — Template components (headers, body, footer, buttons, limits): https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components

[^34]: Meta — Template review: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-review

[^35]: Meta — Error codes: https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes

[^36]: Meta — Template pausing: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-pausing

[^37]: Meta — Template Library: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-library

[^38]: Meta — Pricing on the WhatsApp Business Platform (including the rate cards effective 1 Oct 2026 and 1 Jan 2027): https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

[^39]: Meta — Supported languages: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/supported-languages

[^40]: Meta — Template management (editing limits): https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-management

[^41]: Microsoft Learn — Build skills for Copilot Chat: https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills

[^42]: Microsoft Support — Create and edit skills in Microsoft 365 Copilot: https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot

[^43]: Microsoft Learn — Customize Cowork (upload a skill or plugin): https://learn.microsoft.com/en-us/copilot/cowork/cowork-customize

[^44]: Microsoft Learn — Use Cowork: https://learn.microsoft.com/en-us/copilot/cowork/use-cowork

[^45]: Agent Skills — Specification: https://agentskills.io/specification

[^46]: QuickWA — WhatsApp marketing rules in Israel: https://quickwa.com/blog/whatsapp-marketing-rules-israel

[^47]: LawBuzz — article on the Israeli Spam Law (section 30A): https://www.lawbuzz.co.il/lawnews/1252620/

[^48]: Unicode Standard Annex #9 — Unicode Bidirectional Algorithm: https://www.unicode.org/reports/tr9/
