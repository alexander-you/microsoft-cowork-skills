# Microsoft Cowork skills

Community skills for Microsoft 365 Copilot [Cowork](https://learn.microsoft.com/en-us/copilot/cowork/use-cowork) and Copilot Chat. Each skill is packaged as a ZIP you can download and upload into your own Cowork.

[עברית למטה](#עברית)

> [!IMPORTANT]
> This is an independent community project, provided **as is** and without warranty.
>
> - It isn't affiliated with or endorsed by Meta or WhatsApp.
> - It isn't an official Microsoft product, and Microsoft doesn't support it.
> - It isn't legal advice.
>
> Read the [disclaimer](DISCLAIMER.md) before you use it.

## Skills

| Skill | What it does | Download |
| --- | --- | --- |
| [WhatsApp Utility templates](skills/whatsapp-utility-template/SKILL.md) | Checks, fixes and drafts WhatsApp Business templates so Meta is likely to classify them as Utility (service messages) rather than Marketing. Works in Hebrew and English. | [whatsapp-utility-template.zip](https://github.com/alexander-you/microsoft-cowork-skills/raw/main/dist/whatsapp-utility-template.zip) |

The download links always get the latest version. Numbered versions, each with its SHA-256 checksum, are on the [Releases page](https://github.com/alexander-you/microsoft-cowork-skills/releases).

## WhatsApp Utility templates

### What it does

- **Check and fix.** Paste a template: plain text, the text from a screenshot, or Cloud API JSON. The skill:
  - predicts the category;
  - lists every problem, sorted into hard violations, category risks and polish;
  - returns a fixed version, or suggests splitting the message into a Utility template and a separate Marketing one.
- **Draft.** Describe the situation. The skill asks what triggers the message and what the customer did. Then it writes a Utility-ready template with variables, realistic sample values and functional buttons.
- **Mechanical checks.** A bundled script checks lengths, variables, sample values, buttons, links and the language code. If scripts can't run, the skill uses a manual checklist instead.
- **Hebrew and English.** It catches Hebrew-specific risks, such as words like מבצע or הנחה, right-to-left text around `{{1}}` variables, and ₪ amounts. It replies in your language.
- **API-ready.** On request, it returns the Cloud API JSON payload for the template.

### What it doesn't do

- It doesn't send messages or submit anything to Meta. You copy the result into WhatsApp Manager or your provider's tool.
- It can't guarantee approval or the Utility category. Meta makes the final decision at review and can change it later.
- It won't disguise marketing as a service message. When a message is really promotional, the skill says so and suggests a split.

### Install

Before you start, check the requirements:

- In Copilot Chat, skills require Microsoft Copilot (Premium). They aren't available to Copilot Chat (Basic) users.
- Skills aren't supported in tenants that use Microsoft Purview Information Barriers.
- Custom skills don't run in the mobile apps.

To install the skill in Cowork:

1. Download [whatsapp-utility-template.zip](https://github.com/alexander-you/microsoft-cowork-skills/raw/main/dist/whatsapp-utility-template.zip). Don't unzip it.
2. Open Cowork, and select **Plugins** in the left navigation.
3. Select **Add** (or the arrow next to it) > **Upload**, and choose the ZIP. Cowork validates the file and saves the skill to your OneDrive.
4. Start a new conversation, and try one of the prompts below.

To update to a newer version, delete the old skill from its detail page first. If a skill with the same name already exists, Cowork keeps both and adds a number to the new skill's name.

In Microsoft 365 Copilot Chat, select **Plugins** > **Add** > **Upload**, and choose the same ZIP. In Outlook and Teams, switch to **Cowork** in Copilot to reach the **Plugins** page.

To share the skill with colleagues, open its detail page and select **Share**. Choose **Specific users in your organization**, add them, and select **Publish**.

A skill runs as instructions to the AI, so only upload skills from sources you trust. You can review every file in this repository before you upload it. Microsoft's instructions: [Customize Copilot Cowork](https://learn.microsoft.com/en-us/copilot/cowork/cowork-customize) and [Build skills for Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills).

### Try it

- "Check this WhatsApp template and tell me whether Meta will classify it as Utility: …"
- "Draft a WhatsApp utility template that tells customers their delivery is delayed."
- "Why was my template approved as Marketing? Here's the text: …"
- "Split this message into a Utility template and a Marketing template: …"

If Copilot doesn't pick the skill on its own, mention it by name: "Use the whatsapp-utility-template skill."

### What's in the ZIP

| File | Purpose |
| --- | --- |
| `SKILL.md` | The workflow Copilot follows |
| `references/utility-rules.md` | Category rules, grey areas, the split rule, review, appeals and enforcement |
| `references/component-limits.md` | Lengths, variables, buttons, error codes and every validator finding |
| `references/hebrew-guide.md` | Hebrew wording, right-to-left text and the Israeli context |
| `references/examples.md` | Utility patterns, before → after rewrites and splits |
| `references/output-format.md` | The answer format and Cloud API JSON |
| `scripts/validate_template.py` | Mechanical checks. Python standard library only, with no network access. |
| `DISCLAIMER.md`, `LICENSE.txt` | The disclaimer and the MIT License |

### The research behind it

The skill is based on [Building WhatsApp templates that Meta classifies as Utility](research/whatsapp-utility-templates-research.md), last verified on 22 December 2026. The report separates Meta's official rules from vendor tips and includes a Hebrew localization section.

Meta changes these rules often. Check the [official template categorization guidelines](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization) before you rely on any of it.

## For contributors

The scripts need Python 3.9 or later and nothing outside the standard library.

```sh
python3 -m unittest discover -s tests     # validator and package tests
python3 tools/build_skill.py              # rebuild dist/*.zip
python3 tools/build_skill.py --check      # check the skill rules and that dist/ is up to date
```

```text
research/          Source research
skills/<name>/     One folder per skill: SKILL.md, references/, scripts/
dist/<name>.zip    Ready-to-upload packages, built by tools/build_skill.py
tools/             The build script
tests/             Tests (not shipped in the ZIP)
```

The build adds `DISCLAIMER.md` and `LICENSE` (as `LICENSE.txt`) to every ZIP. It also checks the Cowork rules: the name and description, the SKILL.md size, file types, file count, package size, and that every file SKILL.md mentions is in the package.

When Meta changes the rules:

1. Update the research and the skill's references.
2. Update the validator, including `VERSION` and `RULES_VERIFIED` in `validate_template.py`.
3. Run the tests and rebuild the ZIP.

## License and disclaimer

[MIT License](LICENSE). Read the [disclaimer](DISCLAIMER.md) too.

WhatsApp and Meta are trademarks of Meta Platforms, Inc. Microsoft, Microsoft 365 and Copilot are trademarks of the Microsoft group of companies. They're used here only to identify the products the skills work with.

---

<div dir="rtl">

# עברית

סקילים קהילתיים ל-[Cowork](https://learn.microsoft.com/en-us/copilot/cowork/use-cowork) ול-Copilot Chat של Microsoft 365 Copilot. כל סקיל ארוז כקובץ ZIP שאפשר להוריד ולהעלות ל-Cowork שלכם.

> **חשוב:** זהו פרויקט קהילתי עצמאי שניתן **כמות שהוא (AS IS)**, ללא אחריות.
>
> - הוא אינו קשור ל-Meta או ל-WhatsApp, והן אינן מאשרות אותו.
> - הוא אינו מוצר רשמי של Microsoft, ו-Microsoft אינה תומכת בו.
> - אין בו ייעוץ משפטי.
>
> קראו את [הסרת האחריות](DISCLAIMER.md) לפני השימוש.

## תבניות Utility לוואטסאפ

**הורדה:** [whatsapp-utility-template.zip](https://github.com/alexander-you/microsoft-cowork-skills/raw/main/dist/whatsapp-utility-template.zip)

הקישור מוריד תמיד את הגרסה האחרונה. גרסאות ממוספרות, כל אחת עם סכום ביקורת SHA-256, נמצאות [בדף ה-Releases](https://github.com/alexander-you/microsoft-cowork-skills/releases).

### מה הסקיל עושה

- **בדיקה ותיקון.** מדביקים תבנית: טקסט, טקסט מצילום מסך או JSON של Cloud API. הסקיל:
  - מעריך לאיזו קטגוריה התבנית צפויה להיכנס;
  - מפרט כל בעיה, לפי חומרה: הפרה חוסמת, סיכון לקטגוריה או שיפור;
  - מחזיר גרסה מתוקנת, או מציע לפצל את ההודעה לתבנית Utility ולתבנית Marketing נפרדת.
- **ניסוח.** מתארים את המצב. הסקיל שואל מה מפעיל את ההודעה ומה הלקוח עשה, ואז כותב תבנית שמתאימה ל-Utility, עם משתנים, ערכים לדוגמה וכפתורים פונקציונליים.
- **בדיקות טכניות.** סקריפט מצורף בודק אורכים, משתנים, ערכים לדוגמה, כפתורים, קישורים וקוד שפה. אם אי אפשר להריץ סקריפטים, הסקיל עובד לפי רשימת בדיקה ידנית.
- **עברית ואנגלית.** הסקיל מזהה סיכונים שייחודיים לעברית, כמו המילים "מבצע" או "הנחה", טקסט מימין לשמאל סביב משתנים כמו `{{1}}`, וסכומים ב-₪. הוא עונה בשפה שלכם.
- **מוכן ל-API.** לפי בקשה, הוא מחזיר גם JSON של Cloud API.

### מה הוא לא עושה

- הוא לא שולח הודעות ולא מגיש דבר ל-Meta. את התוצאה מעתיקים ל-WhatsApp Manager או לכלי של הספק שלכם.
- הוא לא יכול להבטיח אישור או סיווג כ-Utility. ההחלטה הסופית היא של Meta בזמן הבדיקה, ו-Meta יכולה לשנות אותה גם אחר כך.
- הוא לא יסווה שיווק כהודעת שירות. כשההודעה שיווקית במהותה, הסקיל אומר זאת ומציע לפצל.

### התקנה

לפני שמתחילים, בדקו את הדרישות:

- ב-Copilot Chat, סקילים דורשים Microsoft Copilot (Premium). הם לא זמינים למשתמשי Copilot Chat (Basic).
- סקילים לא נתמכים בארגונים שמשתמשים ב-Information Barriers של Microsoft Purview.
- סקילים מותאמים אישית לא פועלים באפליקציות לנייד.

כדי להתקין את הסקיל ב-Cowork:

1. הורידו את [whatsapp-utility-template.zip](https://github.com/alexander-you/microsoft-cowork-skills/raw/main/dist/whatsapp-utility-template.zip). אל תחלצו את הקובץ.
2. פתחו את Cowork ובחרו **Plugins** בתפריט הניווט השמאלי.
3. בחרו **Add** (או את החץ שלידו) ואז **Upload**, ובחרו את קובץ ה-ZIP. המערכת בודקת את הקובץ ושומרת את הסקיל ב-OneDrive שלכם.
4. פתחו שיחה חדשה ונסו אחת מהבקשות שלמטה.

כדי לעדכן לגרסה חדשה, מחקו קודם את הסקיל הישן מדף הפרטים שלו. אם כבר קיים סקיל באותו שם, המערכת שומרת את שניהם ומוסיפה מספר לשם של הסקיל החדש.

אם הממשק שלכם בעברית, שמות הכפתורים עשויים להופיע בתרגום.

ב-Copilot Chat של Microsoft 365: בחרו **Plugins**, אחר כך **Add** ואז **Upload**, ובחרו את אותו קובץ ZIP. ב-Outlook וב-Teams, עברו ל-**Cowork** ב-Copilot כדי להגיע לדף **Plugins**.

כדי לשתף את הסקיל עם עמיתים, פתחו את דף הפרטים שלו ובחרו **Share**. בחרו **Specific users in your organization**, הוסיפו אותם ובחרו **Publish**.

סקיל פועל כהנחיות לבינה המלאכותית, ולכן העלו סקילים רק ממקורות שאתם סומכים עליהם. אפשר לעבור על כל הקבצים במאגר הזה לפני ההעלאה.

### נסו את זה

- "בדוק לי את תבנית הוואטסאפ הזאת ותגיד אם היא תסווג כהודעת שירות: …"
- "נסח לי תבנית וואטסאפ להודעת שירות על עיכוב במשלוח"
- "למה התבנית שלי סווגה כשיווקית? זה הטקסט: …"
- "תפצל לי את ההודעה הזאת לתבנית שירות ולתבנית שיווקית: …"

אם Copilot לא בוחר בסקיל לבד, ציינו אותו בשם: "השתמש בסקיל whatsapp-utility-template".

### המחקר

הסקיל מבוסס על [המחקר](research/whatsapp-utility-templates-research.md) (באנגלית), שנבדק לאחרונה ב-22 בדצמבר 2026. המחקר מפריד בין הכללים הרשמיים של Meta לבין טיפים של ספקים, וכולל פרק על התאמה לעברית ולישראל.

Meta משנה את הכללים לעיתים קרובות. לפני שאתם מסתמכים על המידע, בדקו את [ההנחיות הרשמיות לסיווג תבניות](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization).

### רישיון והסרת אחריות

[רישיון MIT](LICENSE). קראו גם את [הסרת האחריות](DISCLAIMER.md).

</div>
