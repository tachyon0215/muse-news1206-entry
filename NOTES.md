# Notes — news selection for 6 December 2026

All stories were dated / reported 6 December 2026 and cross-checked
across the Manila Times world page dated 6 Dec 2026 (AP / AFP / Reuters
wires), the Jiji international list for 6 Dec, and wire follow-ups
(Al Jazeera, Arab News, WSJ, CNN, Xinhua, Ahram Online).

1. **China — tunnel fire kills 26** — a truck blaze in the Jikeng tunnel
   on the Shenyang-Haikou expressway in Fujian trapped vehicles; 26 dead,
   the deadliest road tunnel fire in years (AFP, Xinhua/CCTV).
2. **Hormuz — US F-16 goes down** — the pilot ejected near Oman and a
   Saronic Corsair drone boat helped rescue him; cause under
   investigation, Iran claimed friendly fire (AP, WSJ, CNN).
3. **Riyadh — missile downed** — the Saudi-led coalition downed a
   missile bound for Riyadh amid Houthi threats (Manila Times, roundups).
4. **Pakistan — mine camp attacked** — gunmen attacked a gold-mine camp;
   hostages, including foreign nationals, were killed (Manila Times,
   Jiji, roundups).
5. **Texas — firing-squad execution** — the US executed former Army
   major Nidal Hasan for the 2009 Fort Hood shooting, the military's
   first firing-squad execution in 81 years (Jiji, roundups).
6. **Gaza — floods threaten tent families** — winter flooding of tent
   camps raised health risks as sewage and sanitation systems remain
   damaged (AP via Manila Times / Ahram Online).

## Design choice

Three layouts were rendered with Pillow and compared against the
judge's task (one image that best sums up the day, judged only by what
the image itself shows):
- A: 2x3 newspaper grid — rejected: panels were mostly empty space and
  the source line overlapped the bottom panels.
- B: hero panel for the tunnel fire plus five compact rows — rejected:
  the compact rows clipped several detail lines.
- C: single-column list of six full-width rows — **selected**: every
  headline and detail line is fully legible, no clipping, no overlap,
  and the six stories span disaster, war, attack, justice and
  humanitarian news across Asia, the Middle East and the US, with the
  date prominent. Refined only by adding the source line in the foot
  space.

Final image: 1024x1024 PNG, 91,945 bytes, deterministic
(sha256 190d6180ce425698ef90bb76916d1a1be1f1c359ff376189bcbc334c023385ab),
verified by running draw.py and main.py twice with identical bytes.
