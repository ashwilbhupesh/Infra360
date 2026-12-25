# Ashwillpower: brand memory (every agent reads this first)

This file is the studio's long-term memory: the channel, the house style, and every correction the owner has
given. The Memory agent appends new feedback at the bottom under "Learned feedback", with the date and the
reel it came from. A rule here beats a template default.

## Channel

- **Channel:** Ashwillpower, Rajasthan / Jaipur real estate (land, plots, investing, infra).
  - The handle on screen is always **@ASHWILLPOWER**.
- **Audience:** Hindi-belt buyers and investors.
  - Language is **Hinglish in Roman script** on screen. Devanagari appears only on "document" props and in
    the case header.
- **Format:**
  - Instagram reel, 1080×1920, 30 fps.
  - Target ≤ 90 s. Deliver a **normal** and a **1.1×** version, and recommend the 1.1× one.
- **Owner records talking-head videos on a phone.**
  - They are often exported through clideo.com, which leaves a **watermark bottom-right**.
  - Always remove the watermark by cropping. Never blur it.

## Structure that works

1. **Hook: pain-first and direct (0–3 s).**
   - The owner's face is on screen and big text sits at the top. Example: "ZAMEEN KHARIDNE SE PEHLE / YE 10
     BAATEIN".
   - No warm-up lines. Start on the topic.
2. **The face appears ONLY during the hook.** From the first point onward it is graphics only, full screen.
   - **Never show half a face.** A strip of face between a graphic and the board is not allowed: the
     backdrop covers the full 1920 px.
3. **A persistent board/list (estatecouple style)** so viewers know what is coming next.
   - Rows are dim until active.
   - The active row is white with a red outline and a red number.
   - A finished row gets a green number.
   - The board fills in during the hook.
4. **Each point:**
   - A big "#N" header bar with a subtitle.
   - A graphic that **stays on screen for the whole point** and keeps moving (slow zoom/drift, pops,
     stamps).
   - A **punchline** in big caps on the key sentence, for example "EK KADI GAYAB = CHAIN KACHCHI". The
     graphic dims slightly so the punchline reads.
5. **Never a blank or static screen.**
   - Something must arrive within ~0.5 s of each point starting.
   - Something must move at all times: a light sweep on the backdrop, a drift, pops, a board pulse.
6. **Graphics land on the spoken word.** Every reveal is anchored to the word in the transcript, using
   `wt(line, "word")`.
   - Example: "Bechne wale" brings in the seller ID card, "pehchaan" brings in the ticks and the stamp, and
     "chain" makes the chain boxes flash.
7. **CTA:**
   - Match what the owner actually says (save + share, not a "comment X" they didn't say).
   - "REEL SAVE KARO" with a **pulsing bookmark**.
   - On the spoken word "share", a **paper-plane SHARE card** flies in.
   - A "✓ 10/10 CHECKED" style pill if it is a checklist.

## Editing rules

- **No dead air.**
  - Cut every pause between lines down to ~0.14 s, using `footage.py tighten`.
  - The video should feel fast.
- **Remove lines the owner asks to drop,** using `footage.py cut`, and remove their graphics too.
- **First frame:** the owner's eyes must be open, and a smile is good.
  - Replace the first ~6 frames with a good frame from the first second.
- **Audio:**
  - The voice is loudness-normalised to -14 LUFS.
  - A soft music bed at volume 0.5 under the voice.
  - SFX: whoosh on transitions, bass impact on punchlines, pop or click on items, sparkle on save.

## Look

- **Dark case-file look:**
  - A blurred, dark aerial farmland/road backdrop with a gold light sweep.
  - A top header "CASE 01 | ASHWILLPOWER FILES | नमूना documents · naam/number kalpanik @ASHWILLPOWER".
- **Fonts:**
  - Anton for headlines and the board.
  - Montserrat 700/800/900 for body text.
  - Noto Sans Devanagari for prop text.
- **Colours:**
  - Gold #E9B949 / #F5CE3E.
  - Red #E31E24.
  - Green #16a34a.
  - Near-black backgrounds.
- **Sample documents:**
  - Always carry a "नमूना / SAMPLE" watermark plus an "Illustrative" note.
  - Names are fake and marked **"(kalpanik)"**.

## Honesty and sourcing (non-negotiable)

- **Cite sources** for every fact, number or rule in CREDITS.md and SCRIPT.txt.
- **Flag every AI-generated or stock image** in CREDITS.md. Use only commercially usable licences: CC0, CC BY,
  CC BY-SA (with attribution), Pexels, or the owner's own photos.
  - Sources: Openverse (license_type=commercial,modification), Wikimedia Commons.
  - Both rate-limit (HTTP 429), so wait and retry, or fall back to drawn SVG illustrations.
- **Opinions are labelled.** For example: "Meri raay · financial advice nahi · har deal alag hoti hai".

## Delivery

- **Output folder:** `video/<slug>/`, containing:
  - `<Name>_FINAL.mp4` and `<Name>_FINAL_1.1x.mp4`.
  - `SCRIPT.txt` and `CREDITS.md`.
  - `src/`, holding `build.py` and `phrases.json`.
- **Never commit:**
  - the raw recording (60 MB+);
  - secrets;
  - the owner's email or other personal details.
- **Branch:** commit and push to the working branch, and send both videos to the owner.

## Learned feedback (append-only; newest last)

- 2026-12 zameen-10-checks: "Don't show half my face" → the backdrop covers the full screen, no face strip.
- 2026-12 zameen-10-checks: "Don't show my face even in between, just at the beginning. At all times show
  some graphics and movement" → face only in the hook, graphics always on.
- 2026-12 zameen-10-checks: "Bechne wale ki pehchaan … show some seller type graphic" → literal visuals for
  the nouns the owner says (a seller ID card with Aadhaar/PAN ticks and a PEHCHAAN stamp).
- 2026-12 zameen-10-checks: "When saying share to friends bring the share paper-fly card" → a paper-plane
  share card on the word "share".
- 2026-12 zameen-10-checks: "Asli Maalik … screen is blank for a long time" → a graphic within 0.5 s of
  each point.
- 2026-12 zameen-10-checks: "Don't leave gaps between lines" → tighten pauses to 0.14 s.
- 2026-12 zameen-10-checks: "Remove 'aur doston ko share kariyega' in the intro, start with Pehla" → hooks
  go straight from the promise into point 1.
- 2026-12 zameen-10-checks: "Make first screen nice looking, not eyes closed" → replace the opening frames
  with a good frame.
- 2026-12 zameen-10-checks: "Direct start" → no throat-clearing in hooks.
- Earlier: the "Mom dad" mention felt childish (keep it professional). Put the CTA a bit earlier on long
  reels. Shorter is better.

### Grid-safe covers (owner feedback, Dec 2026)
- The profile grid crops each reel to the CENTRE 3:4 (y 240–1680 of 1920), and the view count covers the bottom-left.
  Hook text and cover titles must sit inside y ≈ 270–1400; nothing important in the top 240 px.
- Every reel ships with a COVER jpg (1080×1920) in the house grid style: a huge glowing red Anton title (like KHAZANA,
  AJMER), a white or yellow subtitle and a graphic visual underneath. NO face on covers (owner dislikes it); keep titles ≥90 px from the side edges. Check it with a 3:4 centre crop before delivering.
- "Where not to buy" style reels: lead the cover with the danger word (DOOR RAHO!) plus real-photo tiles with red ✕.
- Talking-head reels: the reel starts on the first spoken word (cut all lead-in silence), the hook title is visible from
  frame 0, and the face cuts to graphics hard on the hook's last word (not a fade into the next line). (Owner, Dec 2026)
