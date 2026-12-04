---
name: copy-and-microcopy
description: >
  Write sharp, human website copy and product microcopy without AI clichés:
  fact-sheet grounding, 12 non-AI voice registers, first- and second-gen AI
  tell budgets, UX error/empty/destructive copy formulas, and ICU/Intl i18n
  discipline. Load when writing or auditing site copy and UI text.
---

# Website Copy, Voice & Product Microcopy

## When to Invoke
- Writing landing-page headlines, body copy, and CTAs from scratch.
- De-AI-ing generic marketing prose or removing AI copy tells.
- Writing or auditing product UI copy (buttons, labels, toggles, forms, error messages, empty states, destructive confirmations, toasts, and localized strings).

## When Not to Invoke
- Pure CSS/layout refactors where all user-facing strings are locked.

## 1. Marketing Copy: Fact Sheet & 12 Voice Registers

Write copy **before** locking final section layouts.

1. **Build a Fact Sheet first**: List only verified facts supplied by the brief or client source (what it is, who uses it, real numbers, real limitations, real geography). Never fabricate testimonials, uptime percentages, user counts, logo walls, or case studies; mark unbriefed facts as explicit placeholder slots.
2. **Pick a real Voice Register (ban Register 0 — default AI marketing voice)**:
   1. *Facts only* (specs, materials, dimensions, price — zero adjectives)
   2. *Technical and dry with proof* (exact mechanisms, latency, architecture)
   3. *Founder's letter* (direct first-person conviction, named tradeoff)
   4. *Self-aware and playful* (light wit grounded in real product specifics)
   5. *Literary and formal* (measured cadence, concrete imagery, heritage)
   6. *Proper nouns and restraint* (specific places, tools, craftspeople)
   7. *Sensory facts, second-person present* (tactile physical scene)
   8. *Historical scene* (origin story anchored in a real year/problem)
   9. *Plain-spoken activist* (clear stance against an industry norm)
   10. *Refusal and narrowness* (explicitly states who this is NOT for)
   11. *Product as hero* (interface/object speaks; minimal surrounding prose)
   12. *Hurried and conversational* (short spoken sentences, zero ceremony)
3. **Word budgets**: Keep marketing hero text to headline (`<= 7` words / `<= 50` chars), one plain sentence (`<= 12` words), and `1–2` actions. Keep marketing screens concise (`~40–80` words per `900px` viewport; `<= 450–900` words per landing page depending on depth). Never echo the same fact across `4+` sections or restate a heading in the closing line.

## 2. First-Gen & Second-Gen AI Copy Tell Budgets

### Hard Bans (Zero Tolerance Outside Literal Trade Usage)
- **AI buzzwords**: `delve`, `tapestry`, `realm`, `elevate`, `unlock`, `unleash`, `seamless`, `effortless`, `cutting-edge`, `next-generation`, `next-gen`, `revolutionize`, `supercharge`, `empower`, `bespoke`, `leverage`, `powerful`, `robust`, `world-class`, `best-in-class`, `industry-leading`, `mission-critical`, `future-proof`, `nestled`. *(Literal physical trade uses such as "bespoke tailoring" or "2,000 W motor" are exempt.)*
- **Filler openers & stock CTAs**: `"Built for the modern team"`, `"In today's fast-paced landscape"`, `"Scroll to explore"`, `"Discover more below"`, `"quietly trusted by"`, paired generic secondary `"Learn more"` / `"Get started"` / `"Book a demo"`.
- **Default-cast invented names**: Never coin `John Doe`, `Jane Doe`, `Sarah Chen/Chan`, `Priya`, `Okafor`, `Elara`, `Marcus`, `Acme`, `Nexus`, `SmartFlow`, `Fieldnote`, `Kestrel`, `Halcyon`, `Lumen`, or `Nimbus` as page brands or testimonials.
- **Template punctuation**: Zero em-dash (`—`) crutches (use commas, colons, periods, or parentheses; en dashes `–` for numeric ranges only), zero decorative section eyebrows (`TRUSTED BY`, `01 / FEATURES`), zero middle-dot chains (`A · B · C`), zero arrows glued to button text (`Explore →`), zero `LABEL // 2026` cyber-stamp headers.
- **Unbriefed demo contact hygiene**: When building a demo without real client contact details, do not invent street numbers, postcodes, GPS coordinates, VAT/register numbers, phone numbers, or fake printed emails (keep forms honest: `data-endpoint=""` stating clearly *"Nothing was sent: this form is not connected yet"*). Never strip real contact details that a client actually supplied.

### Second-Gen Structural Tell Caps (Whole Page)
- Two-fragment punchy headings (`"Built fast. Built right."`): max `1`.
- Number-pair headings (`"Four tools, one workspace"`): max `0–1`.
- Rebuttal / contrast frames (`"X, not Y"`, `"isn't X — it's Y"`, `"rather than"`, `"without the"`): max `2` combined across the entire page.
- Negation runs (`"No bloat. No lock-in. No compromises."`): max `1`.
- Self-congratulatory virtue words (`honest`, `calm`, `quiet`, `actually`, `simply`): max `2`.
- Footer sign-off slogans: `0`.

## 3. Product UI Microcopy Standards

Read existing locale files (`locales/**/*.json`, `messages/*.json`, `*.po`) before writing new UI copy so nouns, verbs, and casing match the product.

- **Pronouns & input verbs**: Address the user directly as `"you"` (never `"the user"`). Avoid `"we"` in error messages. Never mix `"My"` and `"Your"` in one flow; drop unnecessary possessives (`Favorites` > `Your favorites`). Use `select` when supporting both pointer and touch (`click` pointer-only, `tap` touch-only).
- **Tone matrix**:
  - Success, onboarding, empty states -> warm, concise, forward-looking.
  - Routine controls, settings, tables -> neutral, minimal, scannable.
  - Errors & destructive actions -> calm, plain, **zero playfulness** (never `"Oops!"`, `"Whoops!"`, `"Herding pixels"`, or exclamation marks).
  - Security & permanent data loss -> serious, explicit, concrete.
- **Buttons, links & toggles**:
  - Sentence case everywhere. Verb + object buttons (`Save draft`, `Export CSV` — never `OK!`, `Yes`, `No`, `Submit`).
  - Links describe their destination (never `Click here` or ten identical `Learn more` links).
  - Settings toggles describe the **ON** state positively (`Email notifications`, never `Don't send emails` or `Disable notifications`).
  - Placeholders show a realistic format example (`name@company.com`), never instructions or replacements for `<label>`.
  - Cut redundant `successfully` (`Draft saved`, not `Draft saved successfully`) and routine `Please`.
- **Errors**: Place inline beside the failing field (`aria-describedby`), state what happened and the exact fix without blaming the user, and keep all entered input intact.
- **Destructive flows (Undo beats Confirmation)**:
  - Frequent reversible actions -> act immediately + toast with **`Undo`**.
  - Irreversible, multi-item, or shared-impact actions -> modal confirmation:
    - Title: verb + exact object (`Delete "Q3 forecast"?`, never `Are you sure?`).
    - Body: exact items/counts/people affected and permanence.
    - Buttons: matching destructive verb (`Delete forecast`) + `Cancel` (focus the least-destructive action on open).
  - Account/workspace/repository deletion -> require typing the exact name to unlock the disabled delete button.
- **Parallel status & empty states**:
  - Progress -> `Verb-ing + object…` (`Exporting report…`); Done -> `Object + past verb` (`Report exported`).
  - Empty states orient the user and offer **1** primary next action; filtered empty states echo the active query and offer `Clear filters`.

## 4. Internationalization (`Intl.*` & ICU)
- Never concatenate translated fragments around variables or hardcode English plurals (`n === 1 ? "" : "s"`). Use **ICU MessageFormat** (`=0`, `one`, `few`, `many`, `other`) or `Intl.PluralRules`.
- Format numbers, currencies, units, dates, relative times, and lists via native `Intl.NumberFormat`, `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat`, and `Intl.ListFormat`.
- Never wrap prose in fixed-width/height boxes; test copy expansion (`+35–40%` for German/French) and RTL layout direction (`lang`, `dir`, `<bdi>` around mixed-direction spans).
