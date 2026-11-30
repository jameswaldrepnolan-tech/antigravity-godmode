---
name: reel
description: End-to-end vertical Reel production playbook (1080x1920 Remotion motion graphics, Kokoro/ElevenLabs/recorded voice, Whisper word-timed captions, 0-token cloud render & QA, viral gate, and approval delivery). Use when creating a Reel, Short, or vertical explainer.
metadata:
    category: content-production
    freshness: high
    last_verified: "2026-11-30"
license: MIT
---

# Vertical Reel Production System (`/reel`)

One line in -> one algorithm-ready, QA-verified `1080×1920` 30fps vertical video out (`reels/<short-name>/<short-name>.mp4`).

Load `/reelgrowthautomationexpert` for 2026 algorithm mechanics, cohort rotation, hook formulas, and analytics calibration. Read `style.md` and `gameplan.md` (if product-related) before drafting.

---

## Hard Rules & Model Routing

1. **Two Mandatory Human Approvals:** The creator approves **(a) the Script** and **(b) the Storyboard** before final render/delivery. Never auto-post to social media unless the owner has explicitly enabled opt-in `auto` mode in `config.json` with all deterministic checks + `QA >= 9.0/10` passing.
2. **Model Routing & Quota Discipline:**
   - Use **`pro`** (`Claude Opus/Sonnet 5.5` or `Gemini 4 Neon High`) for scripting, hook sharpening, storyboard art direction, and complex Remotion animation.
   - Use **`flash`** (`Gemini 4 Hydrogen`) for caption formatting, timing tweaks, and `style.md` updates.
   - **0-Token Deterministic Tooling:** Offload TTS, Whisper timing, ffmpeg loudness (`-14 LUFS`), dead-spot checks, MP4 rendering, and GitHub Actions cloud builds (`render-reel.yml`) to scripts—never waste LLM turns on them.
3. **1.3-Second Fixation Rule:** Frame 0 MUST already display the hook headline inside the IG safe zone AND show motion. Zero logo intros, zero slow fade-ins.
4. **Truthfulness:** Only show real, live product features and true numbers. Never invent stats, quotes, or fake app screens.
5. **Retry Cap (Loop Breaker):** Cap automated QA fix + re-render cycles at **2 retries** (3 total renders). If still failing, stop and report exact measured failures.

---

## Production Pipeline (Step-by-Step)

### Step 0: Trend Scout (Optional — When Modeling a Format)
If the user names a trend or format:
```bash
node scripts/scout.mjs <topic> "#hashtag" "search words" [links] --watch 5
```
- Inspect `scout/<topic>/covers.png` and frame sheets via `view_file`. Fill in "What wins" in `scout/<topic>/report.md` (hook, premise, length, cuts/sec, captions, ending). Trust same-creator hit/flop pairs most.
- Copy the **format** (structure, pacing, caption rhythm), NEVER someone else's footage, words, characters, or music.
- **Cloud Bot-Wall Fallback:** If cloud machines hit anti-bot walls, NEVER attempt CAPTCHA bypasses—judge from available covers/titles, note the limitation, and offer a local run with `--browser chrome`.
- Confirm **who is on camera**: on-camera recording, voiceover only, or AI voice (Kokoro). Ask alongside the script if unspecified.

### Step 1: Clarify & Cohort Check
- If the prompt is ambiguous on audience or core takeaway, ask 2–3 brief questions max.
- Check `playbook.json` / recent reels to ensure you aren't repeating the same audience cohort or visual template twice in a row. Define the explicit **DM-send share trigger** (*"Who sends this to a teammate/parent and why?"*).

### Step 2: Script & Viral Gate (Approval #1)
- **Length:** 70–130 spoken words (25–45s), or 15–20s for no-voice text reels.
- **Structure:** Hook on word 1 -> real value/tension by second 10 -> one concrete idea per sentence (1 sentence = 1 visual beat) -> end cleanly on the last punch/CTA with no rambling summary.
- **Viral Gate (0-token CLI):** Read `viral.md`, then run:
  ```bash
  node scripts/viral.mjs script reels/<name>/script.txt
  ```
  Iterate until it passes (`>= 8.0` overall and `>= 8` hook).
- **STOP and present the script for approval.** Do not build until approved.

### Step 3: Voice & Word-Level Timestamps
- **Free Voice (Kokoro — default):** Generate full audio with natural sentence pauses (`scripts/voice.mjs`) -> run Whisper word alignment. **The approved script is truth:** keep exact script spelling/words and take only timestamps from Whisper.
- **ElevenLabs:** Single request to the `with-timestamps` endpoint using `.env` key -> derive word start/end from character timings.
- **No Voice:** Time words at a natural reading cadence.
- **Creator Recording (Video or Voice):** Generate draft Kokoro timings first so the creator sees beat lengths. Recording tips: upright 1080p/4K 30fps, window light in front, eye-level, quiet room; after a stumble, pause and redo the sentence (last take wins). Run:
  ```bash
  node scripts/recording.mjs <short-name> <file>
  ```
  It trims pauses `> 0.4s`, keeps the last good take, and writes `edit.json` + `words.json`. Inspect any sentence matched `< 85%` before continuing.

### Step 4: Scene Plan & Storyboard (Approval #2)
- Write `plan.md`: one scene per sentence with exact word timestamps and on-screen visuals.
- Render each scene at its fullest visual moment as a still on one numbered storyboard contact sheet with its spoken line underneath.
- **STOP and show the storyboard sheet for approval.** Redraw requested scenes before animating.

### Step 5: Build in Remotion
- Compose from reusable scene primitives (`src/reels/lib/scenes/`: `KineticHook`, `PhoneChatCard`, `RealAppShowcase`, `DoneAtReveal`, `SplitBeat`, `EndCtaSting`) or `<Footage>` (`src/reels/lib/Footage.tsx`) for creator video.
- **Frame-Driven Motion Only:** Compute every animation from `useCurrentFrame()`. Zero CSS transitions/animations (they flicker in frame-by-frame renders).
- **3D / Blocky Town Scenes:** Use original primitives (`src/reels/lib/blocky/Blocky.tsx`), never third-party game logos/UI/assets, and render with `--gl=swangle`.
- **Visual Craft Floor:**
  - Safe zones (`1080×1920`): Top `220px`, Bottom `420px`, Right `140px` clear of essential text.
  - One font (`Archivo`), smallest text `>= 44px`, brand palette only (`#08110B`, `#F5F7F4`, `#2BEA6A`). No decorative gradients, glows, or stock emojis.
  - Pacing: 0.5–0.75 cuts/sec, never static `> 1.0s`, max 2 moving elements at once. Brand logo ONLY at the end.
  - Captions: Word-timed highlight, 2–5 words per line (or `<Captions onVideo />` over footage).
- **Audio:** Voice leveled to `-14 LUFS`, subtle code-generated SFX on landing beats (`sfx.mjs`), optional low music bed (`-22dB`). Voice always dominates.

### Step 6: Render & Deterministic QA Gate
Render at `1080×1920`, 30fps, `--video-bitrate=12M` (locally or via GitHub Actions `render-reel.yml`).

Run automated QA + visual inspection:
1. **`check.mjs`:** Verifies zero dead spots `> 1.0s`, not overly busy, audio length covers last spoken word, loudness `>= -17 LUFS` (target `-14 LUFS`), and generates `frame0.png` + `check/sheet.png`.
2. **Visual Inspection (`view_file`):** Inspect `frame0.png` and `check/sheet.png` for clipping, safe-zone violations, readability on a phone, and immediate Frame 0 hook punch.
3. **Render Viral Gate:**
   ```bash
   node scripts/viral.mjs video reels/<name>/<name>.mp4
   ```
   (3 averaged runs; ignore audio notes if model cannot hear audio when soundtrack is verified present).
4. Fix failures and re-render (**max 2 automated retries**). Report exact measurements, failures, and fixes.

### Step 7: Review Delivery & Taste Calibration
- Commit and push the verified MP4, then deliver for human review via the configured notification channel (e.g., `cloud-email.mjs` using `REVIEW_EMAIL` / `SMTP_*` secrets, or `/admin/os` review queue — never hardcode personal email addresses in repo files).
- For files `> 20 MB`, send a hosted link/artifact URL instead of an attachment.
- **Taste Feedback Loop:** When the creator gives aesthetic feedback ("calmer", "bigger captions", "snappier cuts"), update both the current Reel AND the numeric rules in `style.md` so future Reels inherit their taste automatically.
