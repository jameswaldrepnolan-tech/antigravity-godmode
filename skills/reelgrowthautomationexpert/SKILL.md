---
name: reelgrowthautomationexpert
description: Operational expertise for autonomous cloud Instagram Reels growth, high-craft Remotion production, visual QA, failure recovery, publishing, and analytics calibration.
metadata:
    category: growth-automation
    freshness: high
    last_verified: "2026-11-30"
license: MIT
---

# Reel Growth Automation Expert (`/reelgrowthautomationexpert`)

Operational playbook for building, testing, and scaling a `$0`-infrastructure, cloud-native Instagram Reels growth engine in Google Antigravity + GitHub Actions + Remotion.

---

## 1. Instagram Reels Algorithm & Breakout Mechanics (2026)

- **Top 3 Ranking Signals:** Watch time / completion rate, **DM Sends (shares per reach)**, and **Saves** (likes matter far less for non-follower breakout).
- **1.3-Second Fixation Window:** Frame 0 MUST deliver immediate visual intrigue + safe-zone hook headline + spoken hook on word 1. Zero logo intros, zero slow fade-ins.
- **Skip Rate Penalty:** If viewers swipe away in `< 3s`, distribution stalls. Open in the middle of relatable tension, never with "Hey guys, today I want to show you..."
- **Non-Follower Breakout:** Reels test on a small pool first. Design every Reel around one explicit share trigger: *"Who would send this to a teammate or parent, and why?"*
- **Optimal Cadence & Windows (US Student-Athletes & Parents):**
  - Quality > volume: 3–4 high-craft Reels/week.
  - **Athlete windows:** 3:30–5:00 PM ET (post-school/pre-practice) & 8:00–10:00 PM ET (homework/wind-down).
  - **Parent windows:** 7:00–8:30 AM ET (morning coffee/commute) & 7:30–9:30 PM ET (evening check-in).

---

## 2. Audience Targeting Matrix & Anti-Fatigue Rotation

Rotate intentionally across 4 cohorts (never repeat the same cohort or visual template twice in a row):
1. **Broad Student-Athletes (HS & College):** 6am practice + late bus + 11:59pm Canvas deadline + "what time are you done?"
2. **Sport-Specific Niches:** XC/Track (meets, splits, early long runs), Soccer/Basketball/Volleyball (tournament weekends, club travel, late coach texts), Swim (5am pool), Football (film + lift + practice).
3. **Academic-Heavy Athletes (AP/IB/Honor Roll):** Lab reports, exam weeks, fitting study blocks around 3-hour practice.
4. **Sports Parents (Paying Decision-Makers):** "Stop asking 'when are you done?'", Sunday week-ahead, 9 PM "Tomorrow" email, juggling multi-kid club schedules.

---

## 3. Hook Formulas, Retention Pacing & Anti-Slop Rules

- **Length:** 25–45 seconds (**70–130 spoken words**), or 15–20s for no-voice text reels.
- **Pacing:** 0.5–0.75 cuts/sec. Never static `> 1.0s`. Max 2 moving elements at once.
- **Proven Hook Structures** *(example domain: student-athletes & parents — swap for your niche)*:
  - *Specific Credibility + Chaos:* "I ran a 2:56 marathon in high school and I still couldn't figure out when I'd be done tonight."
  - *Group Chat / Coach Text Chaos:* "Every coach thinks their app is the only app you check."
  - *Painful Time Math:* "Practice moved to 6am, lab report due at midnight, and my mom just texted 'when are you done?'"
  - *Parent Relief:* "Parents of student-athletes: you don't need 4 group chats to know when practice ends."
- **Anti-Slop / Truthfulness Rules (`product-brief.md` / `gameplan.md`):**
  - Voice: relaxed, witty teammate tone. Short sentences. Concrete details.
  - NEVER corporate, salesy, or AI-sounding ("revolutionize", "streamline", "game-changer", "unlock").
  - ONLY show/claim features LIVE in the app right now (real screens or exact captures).
  - NEVER say "download on the App Store" (if web/PWA), NEVER quote unapproved prices, NEVER invent user counts/testimonials, NEVER show real competitor logos or real people's private data.

---

## 4. Visual Craft Standards (`style.md` + Scene Primitives)

- **Palette:** Ink `#08110B`, White `#F5F7F4`, Accent Green `#2BEA6A`, Quiet `rgba(245,247,244,0.4)`.
- **Typography:** Archivo (`Archivo-latin.woff2`), headlines weight 900 condensed uppercase, captions weight 700, smallest text `>= 44px`.
- **Safe Zones (1080×1920):** Top `220px`, Bottom `420px`, Right `140px` clear of essential text/UI.
- **Visual Variety:** Compose from reusable scene primitives (`KineticHook`, `PhoneChatCard`, `RealAppShowcase`, `DoneAtReveal`, `SplitBeat`, `EndCtaSting`) + real `390px` app captures.
- **Audio:** Voice leveled to `-14 LUFS` (`voice.mjs` or `recording.mjs`), subtle code-generated SFX cues (`tick`, `pop`, `thud`, `check`, `swish`), optional low music bed (`-22dB` under voice). Voice is always the loudest layer.
- **Logo Rule:** Brand logo ONLY at the end of the Reel.

---

## 5. Cloud Pipeline, Model Routing & 0-Token QA

Separate **0-token deterministic media tooling** from **LLM creative direction**:

- **0-Token Cloud Pipeline (`render-reel.yml` on `ubuntu-latest`):** Kokoro TTS + Whisper word timing + Remotion 1080×1920 30fps MP4 (`--video-bitrate=12M`) + `check.mjs` (dead-spot diffing, audio length vs last word, `-14 LUFS` loudness gate, contact sheet) + Frame 0 PNG extraction.
- **Model Routing & Quota Protection:**
  - **`pro` (`Claude Opus/Sonnet 5.5` or `Gemini 4 Neon High`):** Script ideation, hook sharpening, storyboard composition, and Remotion scene motion design.
  - **`flash` (`Gemini 4 Hydrogen`):** Caption formatting, `playbook.json` summaries, mechanical timing adjustments, and `style.md` updates.
  - **NEVER use an LLM for:** ffmpeg loudness normalization, frame-diff dead-spot checks, Whisper transcription, MP4 rendering, or uploading artifacts.
- **Mandatory Visual QA Gate:** Inspect `frame0.png` and `check/sheet.png` + `check/report.json` via `view_file`:
  - Zero dead spots `> 1.0s`
  - Audio covers last word + loudness `>= -17 LUFS` (target `-14 LUFS`)
  - Safe-zone compliance (zero text clipped by IG chrome)
  - Frame 0 has immediate hook + visual contrast

---

## 6. Failure Recovery & Loop Breakers

- **Render/QA Retry Cap:** Cap automated fix + re-render loops at **2 retries** (3 total renders). If still failing `check.mjs` or `viral.mjs`, stop, log exact failure metrics (`dead_spot`, `loudness`, `safe_zone`, `viral_score`), and surface a concise 3-line diagnostic rather than burning weekly quota.
- **Whisper Timing Drift:** The approved script is the source of truth—preserve script spelling/words and map only timestamps from Whisper; flag any match `< 85%`.
- **Cloud Bot-Wall Fallback (`scout.mjs`):** If cloud VMs hit anti-bot walls when downloading reference reels, NEVER attempt to bypass CAPTCHAs—analyze available covers/titles, note the limitation explicitly, and offer a local run with `--browser chrome`.
- **3D Rendering Stability:** Always pass `--gl=swangle` for headless WebGL/3D Remotion renders in Linux cloud containers.

---

## 7. Publishing, Comment-to-DM Funnel & Analytics Calibration

- **CTA:** `"Comment PLAN and I'll send you the link"` (paired with keyword DM auto-reply).
- **Spam-Safe Comment-to-DM:** Use a specific keyword (`PLAN`), vary public comment replies, respect Meta's 24-hour messaging window, never send unsolicited DMs.
- **Operating Modes (`config.json`):**
  - `approval` (default — required unless explicitly switched): Email MP4 + caption + QA score to the configured reviewer address (`REVIEW_EMAIL` env/secret) + surface in `/admin/os`. Never auto-post without explicit human approval.
  - `auto` (opt-in only): Reels passing all deterministic checks + QA `>= 9.0/10` publish via Instagram Graph API resumable upload (`rupload.facebook.com` -> poll `FINISHED` -> `media_publish`), with webhook fallback.
- **Self-Improvement Analytics Loop (Every 5 Reels):**
  - `analytics.mjs` pulls IG Insights (views, reach, 3s hold rate, avg watch time, DM sends/reach, saves, comments) + app signups.
  - Update cohort, hook-archetype, and format weights in `playbook.json` by **one small adjustment at a time**; retire any format whose 3s hold rate or DM-send rate sits in the bottom quartile across 3+ Reels.
