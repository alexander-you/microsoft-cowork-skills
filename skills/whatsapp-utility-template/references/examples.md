# Examples and patterns

Start from the closest pattern and adapt the wording to the business. Keep the structure:

- event first
- specifics in variables
- fixed text at the start and end
- functional buttons

Meta decides at review, so no example is guaranteed.

How to read the tables:

- **Body** is the exact template text.
- **Samples** are realistic values for `{{1}}`, `{{2}}`, … in order, separated by " · ".
- **Buttons** use one of these notations:
  - `URL: label`: the URL is on your own domain, ending in `/{{1}}` when it needs a variable.
  - `Quick reply: label · label`.
  - `Phone: label`.
- Every **Body** in the Utility tables passes `scripts/validate_template.py` with 0 errors and 0 warnings.

## 1. English Utility patterns

| Use case | Body | Samples | Buttons |
| --- | --- | --- | --- |
| Order confirmed | `Hi {{1}}, your order {{2}} for {{3}} is confirmed. We'll send tracking details once it ships.` | Noa · ORD-48213 · $129.90 | — |
| Cash-on-delivery confirmation | `Hi {{1}}, you placed cash-on-delivery order {{2}} for {{3}}. Please confirm below so we can ship it.` | Noa · ORD-48213 · $129.90 | Quick reply: Confirm order · Cancel order |
| Shipped | `Hi {{1}}, order {{2}} has shipped with {{3}}. Expected delivery: {{4}}. Tap below to track it.` | Noa · ORD-48213 · DHL Express · 14 March 2027 | URL: Track order |
| Delivery failed | `Hi {{1}}, we couldn't deliver order {{2}} today because {{3}}. Please choose a new delivery slot below.` | Noa · ORD-48213 · no one was available to sign for it | URL: Choose a slot |
| Payment received | `Hi {{1}}, we received your payment of {{2}} for invoice {{3}}. Your receipt is attached.` | Noa · $129.90 · INV-2027-0042 | Document header (the receipt) |
| Payment reminder | `Hi {{1}}, a reminder that {{2}} for {{3}} is due on {{4}}. If you've already paid, no action is needed.` | Noa · $129.90 · invoice INV-2027-0042 · 14 March 2027 | URL: Pay invoice |
| Appointment reminder | `Hi {{1}}, this is a reminder of your {{2}} appointment on {{3}} at {{4}}. Please confirm or reschedule below.` | Noa · dental check-up · 14 March 2027 · 11:00 | Quick reply: Confirm · Reschedule |
| New sign-in alert | `Hi {{1}}, there was a new sign-in to your account on {{2}} from {{3}}. If this wasn't you, please secure your account below.` | Noa · 14 March 2027 at 11:02 · Chrome on Windows, Tel Aviv | URL: Secure account |
| Auto-debit notice | `Hi {{1}}, a payment of {{2}} will be charged on {{3}} for your {{4}} plan. No action is needed if your details are current.` | Noa · $19.90 · 1 April 2027 · Family | — |
| Support ticket update | `Hi {{1}}, we've logged your request as ticket {{2}}. Our team will reply by {{3}}. You can add details by replying to this message.` | Noa · TCK-30917 · 15 March 2027, 18:00 | — |
| Order-specific survey | `Hi {{1}}, order {{2}} was delivered on {{3}}. How was the delivery? Tap a button below to rate it.` | Noa · ORD-48213 · 14 March 2027 | Quick reply: Good · Okay · Poor |
| Fraud alert (essential) | `Hi {{1}}, we detected unusual activity on your card ending in {{2}}. Please review the steps below to secure it.` | Noa · 4580 | URL: View steps |
| Refund processed | `Hi {{1}}, your refund of {{2}} for returned order {{3}} has been sent to your original payment method. It can take up to 5 business days to appear.` | Noa · $129.90 · ORD-48213 | — |
| Plan ending (neutral) | `Hi {{1}}, your {{2}} plan ends on {{3}}. Your saved settings stay in your account after that date.` | Noa · Family · 1 April 2027 | — |

## 2. Hebrew Utility patterns (language `he`)

All bodies start and end with fixed Hebrew text, use sequential variables and gender-neutral phrasing, and keep ₪ inside the values.

| Use case | Body | Samples | Buttons |
| --- | --- | --- | --- |
| אישור הזמנה | `שלום {{1}}, ההזמנה {{2}} בסך {{3}} התקבלה ואושרה. נשלח עדכון עם פרטי המעקב כשהיא תצא למשלוח.` | נועה · IL-48213 · ₪1,299.90 | — |
| יציאה למשלוח | `שלום {{1}}, הזמנה {{2}} יצאה למשלוח עם {{3}}. מועד מסירה משוער: {{4}}. אפשר לעקוב אחרי המשלוח בכפתור למטה.` | נועה · IL-48213 · דואר ישראל · 14/03/2027 | URL: מעקב משלוח |
| מסירה שלא הצליחה | `שלום {{1}}, לא הצלחנו למסור היום את הזמנה {{2}}. הסיבה: {{3}}. אפשר לבחור מועד מסירה חדש בכפתור למטה.` | נועה · IL-48213 · לא היה מי שיקבל את החבילה | URL: בחירת מועד |
| אישור תשלום | `שלום {{1}}, התקבל תשלום בסך {{2}} עבור חשבונית {{3}}. הקבלה מצורפת להודעה זו.` | נועה · ₪1,299.90 · 2027-0042 | Document header (the receipt) |
| תזכורת תשלום | `שלום {{1}}, תזכורת: התשלום בסך {{2}} עבור {{3}} יגיע למועד הפירעון בתאריך {{4}}. אם התשלום כבר בוצע, אין צורך לעשות דבר.` | נועה · ₪249.00 · חשבונית 2027-0042 · 14/03/2027 | URL: תשלום חשבונית |
| תזכורת לתור | `שלום {{1}}, זוהי תזכורת לתור שנקבע עבורך: {{2}} בתאריך {{3}} בשעה {{4}}. אפשר לאשר הגעה או לשנות את המועד בכפתורים למטה.` | נועה · בדיקת שיניים · 14/03/2027 · 11:00 | Quick reply: אישור הגעה · שינוי מועד |
| התראת כניסה לחשבון | `שלום {{1}}, זוהתה כניסה חדשה לחשבון בתאריך {{2}} ממכשיר {{3}}. אם הכניסה לא בוצעה על ידך, יש לאבטח את החשבון בכפתור למטה.` | נועה · 14/03/2027 בשעה 11:02 · iPhone בתל אביב | URL: אבטחת החשבון |
| הודעה על חיוב קרוב | `שלום {{1}}, סכום של {{2}} יחויב בתאריך {{3}} עבור המסלול {{4}}. אם פרטי התשלום עדכניים, אין צורך לעשות דבר.` | נועה · ₪49.90 · 01/04/2027 · משפחתי | — |
| עדכון פנייה | `שלום {{1}}, הפנייה נרשמה אצלנו במספר {{2}}. נחזור אליך עד {{3}}. אפשר להוסיף פרטים בתשובה להודעה זו.` | נועה · 30917 · 15/03/2027 בשעה 18:00 | — |
| סקר על הזמנה מסוימת | `שלום {{1}}, הזמנה {{2}} נמסרה בתאריך {{3}}. איך הייתה חוויית המסירה? אפשר לדרג בכפתורים למטה.` | נועה · IL-48213 · 14/03/2027 | Quick reply: טובה · סבירה · לא טובה |
| התראת הונאה (essential) | `שלום {{1}}, זוהתה פעילות חריגה בכרטיס המסתיים בספרות {{2}}. הצעדים לאבטחת הכרטיס זמינים בכפתור למטה.` | נועה · 4580 | URL: אבטחת הכרטיס |
| עדכון מדיניות פרטיות (legal) | `עדכנו את מדיניות הפרטיות שלנו בתאריך {{1}}. פרטי השינויים זמינים בכפתור למטה.` | 14/03/2027 | URL: מדיניות הפרטיות |
| החזר כספי | `שלום {{1}}, ההחזר בסך {{2}} עבור הזמנה {{3}} הועבר לכרטיס שבו בוצע התשלום. הסכום יופיע בחשבון תוך 5 ימי עסקים.` | נועה · ₪1,299.90 · IL-48213 | — |
| סיום מנוי (ניטרלי) | `שלום {{1}}, המנוי {{2}} יסתיים בתאריך {{3}}. ההגדרות והנתונים בחשבון יישמרו גם לאחר מועד זה.` | נועה · משפחתי · 01/04/2027 | — |

## 3. Essential notices (no purchase behind them)

These are Utility only when they're genuinely essential and non-promotional.

| Use case | Body | Samples | Buttons |
| --- | --- | --- | --- |
| Planned outage | `Hi {{1}}, our app will be unavailable on {{2}} between {{3}} and {{4}} for scheduled maintenance. No action is needed.` | Noa · Sunday 14 March 2027 · 02:00 · 04:00 | — |
| Product recall | `Hi {{1}}, a safety recall applies to the {{2}} you bought on {{3}}. Please stop using it and tap below for return and refund instructions.` | Noa · AirPure 300 heater · 2 February 2027 | URL: Recall instructions |
| הפסקת שירות מתוכננת | `שלום {{1}}, השירות לא יהיה זמין בתאריך {{2}} בין השעה {{3}} לשעה {{4}} עקב עבודות תחזוקה. אין צורך לעשות דבר.` | נועה · 14/03/2027 · 02:00 · 04:00 | — |

## 4. Before → after rewrites (surgical fixes)

| ❌ Before (Marketing) | ✅ After (Utility) | Why |
| --- | --- | --- |
| `Thanks for your order {{1}}! 🎉 Use code COMEBACK10 for 10% off next time.` | `Hi {{1}}, your order {{2}} for {{3}} is confirmed. We'll message you when it ships.` | The coupon makes it mixed content |
| `Order {{1}} is on its way! Our festive collection just landed — shop before it sells out.` | `Hi {{1}}, order {{2}} is on its way with {{3}}. Expected delivery: {{4}}. Tap below to track it.` | Product promotion and urgency removed |
| `Your plan expires on {{1}}! Renew now and keep saving.` | `Hi {{1}}, your {{2}} plan ends on {{3}}. Your saved settings stay in your account after that date.` | "Renew now" is an attempt to secure a renewal |
| `Sorry your package {{1}} is late. We've added a $5 credit!` | `Hi {{1}}, order {{2}} is delayed and should arrive by {{3}}. We're sorry for the wait. Reply to this message if you need help.` | Apology plus credit is Marketing |
| `How are we doing? Tell us about your experience!` | `Hi {{1}}, how was the delivery of order {{2}} on {{3}}? Tap a button below to rate it.` | A generic survey made order-specific |
| `תודה על ההזמנה! 🎉 קבלו 10% הנחה בקנייה הבאה עם הקוד SAVE10` | `שלום {{1}}, ההזמנה {{2}} התקבלה ואושרה. נעדכן כאן כשהיא תצא למשלוח.` | The coupon makes it mixed content |
| `ההזמנה שלך בדרך! בינתיים, הקולקציה החדשה כבר באתר — מהרו לפני שייגמר` | `שלום {{1}}, הזמנה {{2}} נמסרה לחברת השילוח {{3}}. מועד מסירה משוער: {{4}}. אפשר לעקוב אחרי המשלוח בכפתור למטה.` | Promotion and urgency removed |
| `המנוי שלך מסתיים ב-{{1}}! חדשו עכשיו ותמשיכו ליהנות מהמחיר המיוחד` | `שלום {{1}}, המנוי {{2}} יסתיים בתאריך {{3}}. ההגדרות והנתונים בחשבון יישמרו גם לאחר מועד זה.` | The renewal push removed |
| `מתנצלים על העיכוב! הוספנו לך זיכוי של 20 ₪ לקנייה הבאה` | `שלום {{1}}, חל עיכוב במשלוח הזמנה {{2}}. מועד המסירה המעודכן: {{3}}. אנו מתנצלים על העיכוב. לשאלות אפשר להשיב להודעה זו.` | Apology plus credit is Marketing |
| `איך היה? נשמח לשמוע מה דעתך עלינו!` | `שלום {{1}}, הזמנה {{2}} נמסרה בתאריך {{3}}. איך הייתה חוויית המסירה? אפשר לדרג בכפתורים למטה.` | A generic survey made order-specific |
| `שלום {{1}}, התור שלך מחר. מוזמנים לנצל 15% הנחה על טיפולים נוספים!` | `שלום {{1}}, זוהי תזכורת לתור שנקבע עבורך: {{2}} בתאריך {{3}} בשעה {{4}}, בסניף {{5}}. לשינוי או לביטול המועד אפשר להשתמש בכפתורים למטה.` | The cross-sell removed; prefix letters aren't glued to variables |

Buttons get the same treatment:

| ❌ Before | ✅ After |
| --- | --- |
| Shop now | Track order |
| Buy again | View order |
| Learn more (pushing a product) | View invoice / Reschedule |
| לחנות | מעקב משלוח |
| לרכישה | צפייה בהזמנה |

## 5. Splitting a mixed template

When the business genuinely wants both the notice and the offer, split them. Don't try to word-fix the offer into Utility.

**English.** The original (Marketing):

`Hi {{1}}, your order {{2}} has shipped! Use code SPRING15 for 15% off your next order.`

- **Template A, Utility** (`order_shipped`): `Hi {{1}}, order {{2}} has shipped with {{3}}. Expected delivery: {{4}}. Tap below to track it.` Button: URL: Track order.
- **Template B, Marketing** (`spring_offer`). Send it separately, and only to people who opted in to marketing:

  `Hi {{1}}, our spring collection is here. Use code {{2}} for 15% off until {{3}}. Reply STOP to stop offers.`

**Hebrew.** The original (Marketing):

`שלום {{1}}, ההזמנה {{2}} יצאה למשלוח! ובנוסף, 15% הנחה על ההזמנה הבאה עם הקוד SPRING15.`

- **תבנית A, Utility** (`order_shipped_he`): `שלום {{1}}, הזמנה {{2}} יצאה למשלוח עם {{3}}. מועד מסירה משוער: {{4}}. אפשר לעקוב אחרי המשלוח בכפתור למטה.` Button: URL: מעקב משלוח.
- **תבנית B, Marketing** (`spring_offer_he`). Send it separately, and only to people who gave explicit consent to advertising messages:

  `פרסומת: שלום {{1}}, כאן [שם העסק]. הקולקציה החדשה כבר באתר. עם הקוד {{2}} מקבלים 15% הנחה עד {{3}}. להסרה מרשימת התפוצה אפשר להשיב "הסר".`

  Replace [שם העסק] with the business name. The "פרסומת" marker, the sender's identity and the opt-out reflect the requirements of Israel's anti-spam law (research §14.9). This is not legal advice.

Template B is expected to be flagged by the validator. It is intentionally Marketing.

## 6. Requests that can't be Utility

Say so honestly, and offer the Marketing route (with marketing opt-in) or a genuinely transactional alternative.

| Request | Category | Honest alternative |
| --- | --- | --- |
| Abandoned-cart reminder | Marketing (retargeting, even if requested) | Marketing template to opted-in users |
| Back-in-stock alert | Plan for Marketing | Marketing template; it exists to drive a sale |
| Birthday or holiday greeting | Marketing (relationship-building) | Marketing template, or none |
| "We miss you" or a win-back offer | Marketing (re-engagement) | Marketing template |
| Renewal offer or "renew now" | Marketing | A neutral "your plan ends on {{3}}" notice can be Utility |
| Generic satisfaction survey | Marketing | Tie it to a specific order, visit or ticket |
| New product, launch or collection | Marketing (awareness) | Marketing template |
| Introducing a new virtual assistant | Marketing | Marketing template |
| Login or verification code | Authentication | Use Meta's Authentication template type |
