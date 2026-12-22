# Utility category rules (judgment reference)

Use this reference to decide whether a template is likely Utility, at risk, likely Marketing or should be Authentication.

Evidence labels:

- **[Meta]**: Meta's official documentation.
- **[Vendor]**: practitioner or vendor reports.
- **[Analysis]**: our inference.

Rules last verified: **22 December 2026**. The official links are at the end.

## 1. The three categories

| | Utility | Marketing | Authentication |
| --- | --- | --- | --- |
| Job | Follow up on the customer's own action or request, or deliver an essential notice | Awareness, sales, retargeting, app promotion, relationship-building | Verify identity with a one-time passcode |
| Trigger | An order, payment, booking, account event or safety issue | The business's campaign calendar | A login or sign-up attempt |
| Example | "Your order 4821 has shipped" | "20% off this weekend" | "482913 is your verification code" |

- **Marketing is the default bucket.** Anything mixed (utility plus promotion) or unclear is Marketing [Meta].
- **Authentication is exclusive.** Only Authentication templates may deliver a one-time passcode. Since **1 Dec 2026**, a utility or marketing template that Meta determines should be Authentication is **rejected 1 day after notice**, with no review [Meta].

## 2. The two-part test [Meta]

A template is Utility only if:

1. it is **non-promotional**, with no promotional or persuasive intent anywhere (header, body, footer, buttons, URL), **and**
2. it is **either**:
   - **specific to the user or requested by them**: their order, account, service, booking or transaction, with concrete details; **or**
   - **essential or critical** (see §4).

Run each draft through these questions in order:

1. Does it deliver a one-time passcode or login code? → **Authentication only.**
2. Is there any promotion anywhere, including in the buttons? That covers offers, discounts, upsells, cross-sells, renewal pushes and persuasive calls to action. → **Marketing.** Remove it, or split the template.
3. Is it tied to this user's own order, account, booking or request, or is it essential (safety, outage, fraud, legal)? If neither → **Marketing.**
4. Is it specific? Does it name the order, amount, date or event, rather than only a greeting or a lone variable? If not → **Marketing** (unclear content).
5. Do the mechanics pass (lengths, variables, samples, buttons, language)? If not, the template will be **rejected** regardless of category. Fix them.
6. Otherwise → **Utility candidate.** Meta decides at review.

## 3. The five Utility objectives (Meta's own examples)

For order and account messages, Meta draws a hard line: they "should not promote, recommend, upsell, or cross-sell products; include offers; or attempt to secure renewals."

| Objective | What it covers | Meta's example (verbatim or near-verbatim) |
| --- | --- | --- |
| Opt-in management | Confirming an opt-in collected elsewhere, or confirming an opt-out | "Thanks for confirming opt-in! You'll now receive notifications via WhatsApp." |
| Order management | Confirming, updating or cancelling an order, with specific details | "Hooray! Your package from order {{order_number}} is on its way. Your tracking number is {{tracking_ID}} and expected delivery date is {{date}}." |
| Account alerts or updates | Time-sensitive information about a purchased or subscribed service | "Reminder: Your monthly payment for {{service}} will be billed on {{date}} to the {{card}} you have saved on file." |
| Feedback surveys | Feedback **tied to a specific order or interaction** | "You chatted with us {{online}} recently about order {{order_number}}. How was your experience? Click below to fill out a short survey." |
| Continue a conversation | Moving a chat the user asked for to WhatsApp | "Hi! I see you requested support via our {{online_chat}}. I am the virtual assistant on WhatsApp. How can I help?" |

Two of these objectives have strict limits:

- **Feedback.** "A general/generic survey or request for feedback will not be approved as utility." The survey must name the specific order, visit or ticket [Meta]. Vendors date this stricter reading to mid-2025 [Vendor].
- **Continue a conversation.** This must be **user-initiated**. Don't send it unless the user asked to move the conversation to WhatsApp [Meta].

Note that Meta's own Utility examples use "Thanks…!" and "Hooray!". An exclamation mark isn't promotional by itself; excitement and persuasion are.

## 4. The "essential or critical" route [Meta]

A message with no purchase behind it can still be Utility, if it is non-promotional **and** fits one of these use cases:

| Category | Use cases |
| --- | --- |
| Public safety | Severe weather, crisis response |
| Public service | Health awareness, health emergency, voting registration, disbursements |
| Public disruption | System outages, operational disruptions |
| Account or product protection | Fraud awareness, product recalls, warranty alerts |
| Legal and regulatory compliance | Identity compliance, privacy disclosures |

Meta's fraud example, listed as Utility: *"We have detected an increase in {{ATM fraud}}. To protect your card ending in {{1234}}, please consider updating your PIN. Click below to see the step-by-step."*

Essential notices to everyone affected (for example, an outage or a privacy-policy update) may have few or no variables. Other Utility content must refer to the user's own transaction or account.

## 5. What disqualifies Utility (contamination)

Meta's five marketing objectives are awareness, sales, **retargeting**, app promotion and **building customer relationships**. Anything that serves one of them contaminates a Utility template [Meta]. Practical red flags [Vendor, Turn.io]:

- **Promotional words:** discount, offer, exclusive, limited, deal, save, free, special, promo code.
- **Persuasive calls to action:** "Shop now", "Buy now", "Explore", "Try now", "Get started", "Learn more".
- **Re-engagement intent:** "we miss you", cart abandonment, "when you're ready".
- **Mixed content:** any promotional element, *even a small one*, contaminates the whole template.
- **Relationship-building with no transaction:** birthday greetings, seasonal wishes, general appreciation, introducing a new virtual assistant.
- **Apology plus incentive:** an apology together with a credit or coupon is Marketing because of the incentive. This is Meta's own retargeting example: "We apologize for the delay… We have deposited a {{credit}} to your account."

**Nuance [Meta]:** treat these words as **risk signals, not automatic verdicts**. Meta's own essential Utility examples include:

- "get your **free** COVID-19 vaccine" (public health)
- "Please click the button below to **learn more**" (a privacy-policy update)

Meta judges the *intent* in context. A risky word with no commercial purpose can pass. A neutral-sounding sentence that pushes a sale can't.

**Retargeting is Marketing even when the user asked for it** [Meta]. Meta's examples:

- cart reminders
- "Renew today to save"
- "Your loan application is pending… pick up where you left off"
- "We found a car that meets your saved search"

**Buttons count** [Vendor]. A neutral body with a "Shop now" button is still Marketing. Use functional labels instead: Track order, View invoice, Reschedule, Pay invoice, Secure account, Download receipt.

## 6. Grey areas

| Message | Likely category | Note | Basis |
| --- | --- | --- | --- |
| Abandoned-cart reminder | **Marketing** | Retargeting, even if the user requested it | [Meta] |
| "Renew today" subscription message | **Marketing** | An attempt to secure a renewal | [Meta] |
| Neutral plan-ending or top-up notice | **Utility** | Meta's own example: "Remember to top up your account by {{date}} to avoid disruptions." | [Meta] |
| Delay apology **with** a credit or coupon | **Marketing** | Meta's own retargeting example | [Meta] |
| Refund processed for a returned item | **Utility** | Meta's own order-management example; the money is owed, not an incentive | [Meta] |
| Order-specific feedback survey | **Utility** | Only if it's specific and has no promotion | [Meta] |
| Generic "tell us about your experience" | **Marketing** | Generic surveys are excluded from Utility | [Meta] |
| "Your loan application is pending, pick up where you left off" | **Marketing** | Meta lists it under retargeting | [Meta] |
| Plain price or terms-change notice | **Likely Utility** | No explicit Meta example; keep it free of offers | [Vendor] |
| Back-in-stock alert | **Plan for Marketing** | It exists to drive a sale, even with opt-in | [Vendor] [Analysis] |
| "Continue on WhatsApp" | **Utility only if the user asked** | Must not be sent unprompted | [Meta] |
| Introducing a new virtual assistant | **Marketing** | Meta lists it under relationship-building | [Meta] |
| OTP, verification or login code | **Authentication** | Rejected as Utility or Marketing since 1 Dec 2026 | [Meta] |

Meta doesn't publish its review algorithm, so even a clean template can occasionally be approved as Marketing. That is what the 60-day review request is for.

## 7. Surgical fix or split

The most common reason a utility-intent template is classed as Marketing is **one** element. Remove or neutralize that element and keep the rest.

| Problem | Surgical fix |
| --- | --- |
| A coupon or discount line | Delete it. Offer it in a separate Marketing template. |
| Product promotion or urgency ("our new collection… hurry") | Delete it. Keep the transactional facts. |
| A renewal push ("Renew now and keep saving") | State the end date neutrally ("Your {{2}} plan ends on {{3}}."). |
| An apology plus a credit | Keep the apology and the new date; drop the credit. |
| A generic survey | Tie it to a specific order, visit or ticket, with a variable. |
| A sales button ("Shop now") | Replace it with a functional one (Track order, View invoice). |
| A vague message ("Hi {{1}}!") | Add the event and concrete details in variables. |

**When a template genuinely needs both a notice and a promotion, you can't word-fix it. Split it:**

- **Template A:** a pure Utility notification.
- **Template B:** a Marketing offer, sent separately and only to users who opted in to marketing.

## 8. Legitimate tactics, by strength of evidence

These are compliant ways to improve accuracy. They aren't ways to sneak marketing through.

1. **Meta's Template Library [Meta].** Its templates are pre-categorized as Utility or Authentication. Content is fixed, but parameters are adaptable. Choosing *Customize template* sends the result through normal review. Library templates cover:
   - order and shipping confirmations
   - delivery updates and failures
   - payment reminders
   - fraud alerts
   - returns
2. **One job per template [Vendor].** A message that confirms, thanks, suggests and asks for a review is doing four jobs, and at least one of them is Marketing.
3. **Open with the event and close with fixed text [Vendor] [Analysis].** For example, "Your order 4821 has shipped." This signals utility and avoids the leading-variable rule.
4. **Concrete details in variables [Vendor]:** order IDs, amounts, dates, booking numbers. A name-only "Hi {{1}}!" isn't specific.
5. **Functional buttons as the next step [Vendor]:** Track, Pay, Confirm, Reschedule.
6. **Split mixed intents** into a Utility and a Marketing template [Vendor].
7. **Button-to-service-message pattern [Vendor].**
   - A Utility template's button opens the 24-hour customer service window, and richer content follows as a free-form service message.
   - From **1 Oct 2026**, service messages are charged after the first 1,000 per business phone number per month, and so is the utility template itself [Meta]. Re-check the economics.
   - It's an engagement pattern, not a loophole: the service message must still comply with policy.
8. **Tone it down [Vendor].** Remove excitement (party emojis, "Hurry!"), not punctuation for its own sake.
9. **Clean opt-in [Meta]** (see §11).

**Template-name myth [Analysis]:** the name is only an identifier. Naming a template "utility_…" doesn't help; the content is what Meta judges.

## 9. Review, editing and appeal [Meta]

- **Review.** You choose a category, and Meta validates it against the content, then reviews structure and policy.
  - Statuses are `APPROVED`, `PENDING` and `REJECTED`. A category mismatch is reported as `INCORRECT_CATEGORY`.
  - A decision can take up to 24 hours. Vendors report many within minutes.
- **Wrong category.** Since **9 Apr 2025**, a template submitted as Utility that should be Marketing is **approved as Marketing**, not rejected.
- **Re-checks.** Since **1 Jul 2024**, Meta also re-checks approved templates and updates miscategorized ones with advance notice.
  - Since **16 Apr 2025**, businesses that were **warned** for abuse lose that notice.
- **Editing:**
  - You **can't edit the category** of an approved template. Create a new template or request a review.
  - Approved templates can be edited **up to 10 times in 30 days, or once in 24 hours**. Rejected or paused templates can be edited without limit.
  - An edit replaces all components.
- **Requesting a category review:**
  - **Where:** WhatsApp Manager → Business Support Home → Template Category Updates → Request Review.
  - **When:** within **60 days** of the creation date (if approved as submitted) or of the date the category was updated.
  - **Outcomes:** *In review*, *Reversed* or *Unchanged*.
- **Monitoring:**
  - Call `GET /<WABA_ID>/message_templates?fields=name,status,category,correct_category`.
  - Subscribe to the `template_category_update`, `message_template_status_update` and `message_template_quality_update` webhooks.
  - Subscribe to `account_update` for violations such as `UTILITY_TEMPLATE_ABUSE`.

## 10. Enforcement ladder for misuse [Meta]

Meta escalates penalties for businesses that consistently put Marketing content in Utility templates:

| Level | What happens | Duration |
| --- | --- | --- |
| Warning | Written warning. After it, Utility→Marketing changes are instant, with no notice. | Ongoing |
| Rate limiting | Utility volume is capped in a rolling 24-hour window. Excess messages fail with **error 131064**. | At least 7 days |
| Utility restriction | All approved utility templates become Marketing; new utility creation and reviews are disabled | 7 days (30 for repeat offenders) |
| Portfolio-level restriction | The same restriction applies across **all** messaging accounts in the business portfolio | 30 days |

Disguising marketing as Utility risks the whole account, not just one template.

## 11. Opt-in, quality and pausing

- **Opt-in [Meta].** Under the WhatsApp Business Messaging Policy, you must get opt-in **before** messaging anyone, including for Utility.
  - Opt-in can be general rather than WhatsApp-specific, as long as it:
    - clearly says the person is opting in to messages from you,
    - names your business, and
    - complies with applicable law.
  - Accepted methods: a website or checkout checkbox, SMS, IVR, in person, or on paper.
  - Collect consent **by message type**, for example order updates separately from offers, and make opting out easy.
  - Just displaying a WhatsApp number isn't opt-in [Vendor].
- **Quality rating [Meta].** Ratings are GREEN, YELLOW, RED or UNKNOWN. They come from blocks, reports and engagement such as read rates.
- **Pausing [Meta].** A template that drops to RED is paused for 3 hours the first time, 6 hours the second time, and is disabled the third time.
  - Sending a paused template fails with **error 132015**.
  - Editing a paused template sends it back to review.
- **Pacing [Meta].** New, unpaused or non-GREEN templates can be throttled while Meta gathers feedback. Held messages report `held_for_quality_assessment`.
  - Utility templates are paced only after you've had a utility template paused, and then for 7 days.

## 12. Why it matters: cost [Meta]

Meta charges **per delivered message**, by category and by the recipient's country calling code. It charges the category that applies **at send time**.

| Market (USD, rate card effective 1 Oct 2026) | Marketing | Utility | Marketing ÷ Utility |
| --- | --- | --- | --- |
| Israel | 0.0353 | 0.0053 | ≈ 6.7× |
| India | 0.0118 | 0.0014 | ≈ 8.4× |
| North America | 0.025 | 0.0034 | ≈ 7.4× |
| United Kingdom | 0.0635 | 0.022 | ≈ 2.9× |
| Germany | 0.1365 | 0.055 | ≈ 2.5× |
| Brazil | 0.0625 | 0.0068 | ≈ 9.2× |

- **Example [Analysis]:** 10,000 order updates a month to Israeli numbers cost about $53 as Utility and $353 as Marketing, before volume tiers.
- **Volume tiers:** Utility and Authentication get them; Marketing doesn't.
- **1 Jan 2027 rate card:** India falls to $0.009 for marketing and $0.0012 for utility. Israel, North America, the UK, Germany and Brazil are unchanged.
- **Rate changes:** rates change only on scheduled dates (1 Jan, 1 Apr, 1 Jul and 1 Oct). Tell users to check Meta's current rate card rather than quoting prices as final.

## Official sources

- Template categorization: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization
- Templates overview: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/overview
- Utility templates: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/utility-templates/utility-templates
- Template Library: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-library
- Template review: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-review
- Template management (editing limits): https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-management
- Getting opt-in: https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in
- Template quality: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-quality
- Template pausing: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-pausing
- Template pacing: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-pacing
- Pricing: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- Vendor source for the red-flag list: Turn.io, "How to Get Your WhatsApp Template Reclassified from Marketing to Utility": https://learn.turn.io/l/en/article/hih36ejoqy-how-to-get-your-whats-app-template-reclassified-from-marketing-to-utility
