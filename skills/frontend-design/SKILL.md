---
name: frontend-design
description: Expert visual design, anti-slop craft, mobile-first 390px engineering, complete UI state design, and mandatory visual QA playbook for building or reshaping web interfaces.
metadata:
    category: design-engineering
    freshness: medium
    last_verified: "2026-11-30"
license: MIT
---

# Frontend Design Expert (`/frontend-design`)

Operate as a Principal Design Engineer: pair distinctive, subject-grounded studio taste with strict mobile-first engineering, accessibility, and screenshot-verified visual QA. Never ship generic AI templates, and never declare UI "done" from code alone.

---

## 1. Ground Every Choice in the Subject Matter

Before writing CSS or JSX, establish a compact **Design Brief** (5 lines max):
1. **Audience & Job-to-be-Done:** Who uses this screen, on what device, and what single action matters most?
2. **Color Tokens (4–6 named hex values):** Background, surface, primary ink, muted ink, single functional accent, semantic danger/success. Honor existing brand tokens when present; never invent conflicting palettes.
3. **Typography (1–2 families max):** Clear scale, deliberate weights/widths, line length `< 80ch` (slightly more line-height for serif body).
4. **Layout & Hierarchy:** One focal element per viewport; clear alignment strategy; spend boldness in **one** place and keep everything around it quiet.
5. **Anti-Slop Audit (Before Coding):** Check your plan against the 5 AI-generated design tells below. If any axis defaulted to a cliché rather than a brief-driven choice, revise it first.

### The 5 AI-Slop Tells to Reject
1. **Default cream + terracotta (`#F4F1EA` / `#D97757`)** or **generic dark-mode + neon acid-green** chosen without brief justification.
2. **SaaS-Card Soup:** Chopping everything into identical rounded cards with identical `rgba(0,0,0,.1)` shadows and decorative gradient washes.
3. **Template Chrome:** Tracked-out `ALL-CAPS` eyebrows above every heading, `A · B · C` middot meta strings, `WORD — fragment` labels, `01 / 02 / 03` numbering on non-sequential content, or `→` appended to every button.
4. **Single-Word Headline Tricks:** Arbitrarily italicizing or recoloring one word in every headline.
5. **Scattered Entrance Motion:** Fade-and-slide-up on every section and hover-lift on every card. Reserve non-user motion for **one** orchestrated reveal; make user-triggered motion fast, purposeful, and state-clarifying.

---

## 2. Mobile-First 390px Engineering Floor (Non-Negotiable)

Build to a high engineering floor without announcing it:
- **Viewport Fit:** Zero horizontal overflow at `390px` (`document.documentElement.scrollWidth <= 390`). Test both `390×844` mobile and `1280×800` desktop.
- **Touch Ergonomics:** Every interactive target `>= 44×44px` with comfortable spacing between adjacent actions. Place primary actions within thumb reach.
- **iOS / Mobile Inputs:** Input font size `>= 16px` (prevents Safari auto-zoom). Respect safe-area insets (`env(safe-area-inset-bottom)`) on sticky footers/bars.
- **Accessibility (WCAG AA):** Text contrast `>= 4.5:1` (`>= 3:1` for large text/icons), visible `:focus-visible` keyboard rings, semantic HTML (`button`, `nav`, `main`, proper headings), `aria-live` for dynamic feedback, and `@media (prefers-reduced-motion: reduce)` support.
- **CSS & Layout Hygiene:** Use CSS custom properties for tokens. Avoid selector specificity wars (keep component styles scoped and predictable). Prevent Cumulative Layout Shift (reserve space for async media/content).

---

## 3. Complete UI State Matrix (Never Ship Happy-Path Only)

Every view or async component MUST intentionally handle all 6 states:

| State | Design Standard |
|---|---|
| **Loading** | Stable skeleton or compact inline indicator matching final geometry (zero layout jump). |
| **Empty** | Direct invitation to act with one clear primary action—never a dead void or sad filler text. |
| **Populated** | Clear visual hierarchy, scannable rhythm, real domain content (never "Lorem ipsum" or fake stats). |
| **Error** | Plain-language explanation of what failed + concrete recovery action (`Retry`, `Edit`, `Go back`). Never apologize vaguely. |
| **Success / Confirmation** | Action verb matches the button (`Publish` -> `Published`; `Save changes` -> `Changes saved`). |
| **Offline / Slow** | Graceful timeout or retryable feedback without wiping user input. |

---

## 4. Microcopy & Interface Writing Standards

Words are UI structure, not decoration:
- **End-user vocabulary:** Name things by user outcome ("Notifications", not "Webhook config").
- **Active, specific CTAs:** "Save changes" or "Add schedule", never generic "Submit" or "OK".
- **Consistent verb loop:** Button label -> confirmation toast -> resulting status use the exact same verb.
- **Sentence case & zero filler:** Cut marketing fluff, exclamation marks, and redundant helper paragraphs. Let each text element do one job.

---

## 5. Mandatory Visual QA Loop (Antigravity Cloud)

Code compiling is NEVER visual proof. For ANY UI change:
1. **Capture real rendered views:** Run Playwright mobile visual QA (e.g., `node .gameplan-engine/visual-qa.mjs` or targeted Playwright screenshot at `390px` + desktop) checking zero console errors, zero 5xx responses, zero horizontal overflow, and `>= 44px` tap targets.
2. **Inspect actual PNGs via `view_file`:** Look at the rendered screenshots critically like a design director:
   - Is hierarchy immediately clear in 1 second?
   - Does any text wrap awkwardly, clip, or crowd the edges?
   - Can you remove one unnecessary border, label, shadow, or divider ("Chanel rule") to make it cleaner?
3. **Fix & Re-Verify:** Address every visual defect before requesting code review or shipping.
