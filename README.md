# Pharma Detective · 藥師偵探 — source files

> **ภาษาไทยสั้นๆ:** branch นี้เก็บไฟล์ต้นฉบับและสคริปต์ที่ใช้สร้างเกม ส่วนเว็บที่ใช้จริงอยู่ใน branch `main`
> ถ้าจะสร้างใหม่ ให้รัน 3 คำสั่งในหัวข้อ "Rebuild" แล้วคัดลอกไฟล์ที่ได้ไปไว้ใน `main`
> ไฟล์ที่สร้างจาก branch นี้ (ณ 8 พ.ย. 2026) ตรงกับที่ deploy อยู่ทุกไบต์
> ตั้งแต่ 8 พ.ย. 2026 ลิงก์หลักคือหน้าเลือกเคส (A อายุ 65, C, D) ลิงก์ `/preview/` เดิมพาไปหน้าเดียวกันบนลิงก์หลัก
> ถ้าจะแก้เนื้อหาเคส ให้อ่านหัวข้อ "Where the content lives" กับ "Rules" ก่อน
> **ถ้าแก้ไฟล์บนเว็บ (branch `main`) ตรงๆ ต้องแก้ที่ branch นี้ด้วย** ไม่อย่างนั้นการสร้างใหม่ครั้งถัดไปจะทับสิ่งที่แก้ไว้

This branch holds everything needed to rebuild the game files on `main`. Nothing here is served to
students. The live site is on `main` (GitHub Pages):

| On `main` | What it is |
|---|---|
| `index.html`, `img/` | the main link: the case chooser, with the instructor hub (open/close cases, counts, links) |
| `case-a/`, `case-c/`, `case-d/` | the three cases |
| `preview/`, `preview/case-a|c|d/` | redirects: the old preview links go to the same page on the main link, keeping `?class=` and `?lang=` |
| `review/` | the professor's review form (finished; results stay on the server) |
| `cloudflare/` | the results & settings server (Cloudflare Worker + D1) |
| `LICENSE.md` | terms of use (course use only, no open licence) |

The layout of `main` may have changed after this branch was saved, so check `main` before copying
files over.

## Rebuild

Needs bash, python3 with Pillow, node (used only for syntax checks) and git (the merge uses `git merge-file`).

```bash
bash build.sh                       # Case A: engine parts → build/pharma_detective_chen.html
bash rebuild_cd.sh                  # Cases C and D (merge, see below) + Case A with save-anywhere → site/case-{a,c,d}/index.html
```

Where the outputs go (from 8 Nov 2026):

- `site/case-a|c|d/index.html` → `main:case-a|c|d/index.html`.
- `root/` is not built: the chooser (`root/index.html`, `root/img/`) and the redirect pages (`root/preview/`) are
  copied to `main` as they are. The chooser's case list (titles, ages, pictures) is in its `CASES` array.

Until 8 Nov 2026 the main link (`main:index.html`) was Case A alone with its original content (age 61), built by
`python3 mk_main.py build/main.html`, and the three cases were under `main:preview/`. `mk_main.py` is kept for the record only.

`rebuild_cd.sh` also runs `sync_t.sh`. That makes a test copy (`site_t/`) that talks to a local results server
instead of the real one.

## How the build works

**Case A is the engine.** `build.sh` joins the parts in this order: `g1_head.html`, `g2_body.html`, `g3*`, `g4*`, `g5*`,
`g6*`, `g7a…g7n`, then `g8_pages.js`.

**Cases C and D are full HTML sources.** They are `cd/c_orig_pregames.html` and `cd/d_orig_presim.html`. Both were
built on an older Case A, kept as `cd/a_base.html`. `rebuild_cd.sh` builds them in four steps:

1. It applies the case add-ons to fresh copies:
   - `cd/mk_cgames.py` + `cd/c_games.js`: Case C hands-on games (hypo rescue, Fosamax morning, height).
   - `cd/mk_dsim.py` + `cd/d_isim.js`: Case D inhaler demos (MDI, spacer, Respimat) with technique scores.
     Since 12 Nov 2026 every part of the drawing that can be tapped carries a dashed 👆 label (`SIM_TAG`, `SIM_TAGS`;
     they follow the device and hide when the part cannot be used), the picture is captioned "tap the picture: the
     inhaler" and the buttons "Uncle Lee's breathing"; a tap on an empty spot makes the labels wave. Students had said
     they could not tell when to press a button and when to tap the picture. The labels name the parts, not the order,
     so the technique score is unchanged.
   - `cd/mk_dacb.py` + `cd/d_acb.js`: Case D anticholinergic pick. Since 12 Nov 2026 it is one red basket ("avoid,
     Beers") and six cards (`ACB_IDS`; the answer `ACB_RED` = Benamine, Peace); a tap puts a card in or takes it out,
     and after Confirm each card that was picked or missed shows a one-line reason (`ACB_WHY`).
   - `cd/mk_dlite.py` (12 Nov 2026): the final battle is lighter. Myths that repeat an earlier hands-on task are
     dropped (P2 = the inhaler demo, P8 = mission 3, P13 = the CrCl calculation), leaving six; each myth has two
     short cards (right / wrong) in bigger type instead of three long ones.
     Later the same day, chapter 4 lost the two missions that repeat earlier cases: m1 (Peace + Clarinase, double
     pseudoephedrine = Case A m1) and m3 (sulfonylurea hypo = Case A m4, Case C m3). Ms Yeh names both at the start of
     the chapter and P14 / P16 count as found. Case D now has 4 missions (`mk_rank.py`: S needs 3 perfect, A needs 2).
     Myth P8 (doubling missed doses at night, the secret) no longer repeats a mission, so it is back (7 myths). The
     epilogue: 'hypo' is good when the secret was found and P8 broken; 'urine' needs m2 only.
     From a tester's notes (same day): timed choices get at least the time to read their options (zh 7, en 15, th 11
     characters a second + 3 s; e.g. the Thai cough emergency 8 -> 30 s), and in the room search the clues no longer
     glow under the mouse and the magnifier cursor covers the whole picture. Case D only; Cases A and C unchanged.
   - `cd/mk_teach.py` + `cd/c_teach.js` / `cd/d_teach.js`: instructor keys and the debrief.
2. `cd/mk_cases.py` does a three-way merge of *(cd/a_base.html → current Case A)* into each case. This way every
   engine change reaches C and D. Conflicts are resolved to the engine side; C = 3 and D = 4 conflicts are expected.
   It then renames the storage keys to each case's own.
3. `mk_resume.py` adds save-anywhere to all three, then `mk_clarity.py` makes right and wrong clear. Students said right/wrong
   wasn't obvious and vanished too fast (Nov 2026). With it:
   - mission results stay until Continue, with a verdict, marks on the cards, the answer and the explanation;
   - boss cards say ✅ / 🔸 / ❌;
   - Continue ignores taps for 0.6 s.
   On Case A, `mk_live_a.py` then adds two things, because Case A shares its saves and published settings with the
   old main link (age 61):
   - the instructor pages regrade the 4–7 Nov 2026 main-link games that were marked wrong only because the age
     chip said 65 (`assets/main_regrade_age_chip.js`, see step 4);
   - questions in a version the instructor published while Case A said 61 (29 Oct 2026) still say "a 61-year-old
     man" in `pp_metformin`; they are read as 65. Nothing else in a published version is changed.
   Last, `mk_lock.py` (all three cases) makes a closed case look closed to the instructor too. Opening Customise turns on
   draft mode for the tab, and draft mode used to skip the lock; now the lock box shows, with a "try it as instructor"
   button in that tab only (8 Nov 2026).
   Then `mk_mobile.py` (all three cases): a double tap no longer zooms the page (`touch-action: manipulation`), and if
   the page is zoomed in anyway a button offers to go back to normal size, or says to pinch where the browser does not
   allow it (9 Nov 2026: students zoomed in on Case C's height game and could not get back).
   Then `mk_rank.py` (all three cases): the rank gates scale with the number of medicine-review missions (S: all but one
   perfect, A: all but two). Case C has 5 missions, so its S gate is 4 (A and D: 5 of 6, unchanged) (10 Nov 2026).
   Case C's interview patience is 13 (max 17) in `cd/c_orig_pregames.html` (the other cases: 10 / 14).
   Last, `mk_zoom.py` (all three cases): pictures (evidence photos, drug bags, labs) open in a full-screen viewer with
   pinch / drag / buttons, and `mk_mobile.py` stops the page itself from zooming. Students said the game kicked them
   out when they zoomed a drug bag; pinch-zooming the scaled stage can run a phone out of memory (10 Nov 2026).
   On Case D, `mk_live_d.py`: questions in a published version are read with the instructor's 長期控制 wording (10 Nov 2026;
   a published version keeps its own copy of the questions, so changing the defaults alone does not reach students).
   Note for wording changes: the Customise "texts" list skips sentences with a variable part (e.g. one that starts with
   "Well said!" only after a right answer) and the questions live in their own tab, so check both.
4. (Retired 8 Nov 2026.) `mk_main.py` reverses `fix_a_age.py`, which changed the age 61 → 65 (birth date from the receipt). It also
   puts back the eight age-61 bag pictures from `assets/case_a_bags_age61.json`. It also sets the eGFR/CrCl age
   chip back to 61; that chip is set outside `fix_a_age.py` and showed 65 on the main link from 4 to 7 Nov 2026.
   Finally it adds `assets/main_regrade_age_chip.js`, so the instructor pages regrade attempts that were marked
   wrong only because of that chip. That gives the main link the original Case A content on the current engine. **Don't run `fix_a_age.py` again: it is already applied.**
   `mk_main.py` only reads its list of edits.

## Where the content lives

| What | Case A | Cases C / D |
|---|---|---|
| Profile, problems, labs | `g3b_case.js` | `cd/c_orig_pregames.html` / `cd/d_orig_presim.html` |
| Evidence items, UI text | `g3_data.js` | same files as above |
| Story, interview, duel | `g7a_story.js`, `g7b_story.js` | same files as above |
| Myth boss, med-review missions, drugs | `g7c_boss.js`, `g7d_medrev.js` | same files as above |
| Pre/post test, reflection questions | `DEFAULT_QUESTIONS` in `g7e_editor.js` | `DEFAULT_QUESTIONS` in the case file |
| Pictures (bags, labs, receipts) | `g3img.js` | inside the case file |

Engine features that are shared by all cases:

| File | Feature |
|---|---|
| `g7g_teacher.js` | instructor pages |
| `g7k_mynotes.js` | My notes |
| `g7l_license.js` | credits / About card |
| `g7m_history.js` | My past games, including case documents once a game is finished |
| `g7n_feedback.js` | the optional feedback question at the end |

Pictures: `imgsrc.py` reads and replaces the base64 images (`get(case, key)`, `put(case, key, image)`, `keys(case)`).
`glyph.py` is the helper that was used to edit printed text on bag pictures with the printer's own glyphs.

## Rules

- **Case A-specific edits** (text or pictures) must also go into `cd/a_base.html`. Otherwise the merge carries
  them into C and D.
- **Case C / D content** is edited in its own case file. Don't change the same lines on both sides (engine and
  case file): the conflict is resolved to the engine side and the case edit is lost.
- **Edits made straight to the live HTML on `main` must be copied here too.** Otherwise the next rebuild undoes them.
  After any change, rebuild and check that the outputs match the files on `main` byte for byte (`cmp`).
- **Pre/post and reflection questions (7 Nov 2026):** 3 pre/post questions and 1 reflection are on in every case. The
  others stay in `DEFAULT_QUESTIONS` with `{off:true}`, so an instructor can switch them back on. On Case A, published
  settings (Customise → Publish) replace these defaults on the live site: the version published on 29 Oct 2026 still has
  6 + 3 on, so the instructor switches the extra ones off in Customise and publishes again.
- Keep all three languages in every text: `['中文','English','ไทย']`.
- The instructor results key is a Cloudflare secret (`TEACHER_KEY`). Never put it in any file.

## Review form

`review_tpl.html` + `mk_review.py` → `review/index.html` (figures in `review/img/`). It is finished; it is kept here
for reference only.

## Tests (optional)

These need Playwright with Chromium, and node 22+ for the local results server.

- `servers.sh` starts the local web servers (8100 = `site_t`) and local results servers (8788/8789) through
  `cf/local_worker.mjs`, which runs `cf/cloudflare/src/index.js` on SQLite.
- `test_case.py` plays a whole case:
  ```bash
  CASE=c python3 test_case.py th practice
  ```
  It also takes `MOBILE=1`, `VIEW=fp` and `GAME_URL=…`. Screenshots and notes go to `t15/`.
- The other tests are smaller checks:

  | Test | Checks |
  |---|---|
  | `lic_test.py` | credits |
  | `hypo_test.py` | Case C hypo game |
  | `inhscore_test.py`, `hold_test.py` | Case D inhaler scoring |
  | `teacher_more.py CASE LANG` | instructor pages, using sessions saved by `test_case.py` |

## Content decisions (professor's review, Nov 2026)

**Case A**
- The receipt birth date means 65 years old. Live on the main link from 8 Nov 2026 (it showed 61 until then).
- Labs: TG/TC reference ranges corrected.

**Case C**
- Age 61.
- Fosamax counts as alendronate only (no vitamin D).
- Microalbumin is shown as a number only, with no A2 stage.
- Hypo rescue: candy is fine; the acarbose point was removed.
- Pre/post questions and reflection questions are case-specific.

**Case D**
- Spiolto is 2 puffs once daily.
- Berotec quantity is 1 inhaler.
- Dosing times on the bags match the times per day.
- Sinbaby is not counted in the anticholinergic sort and is not flagged for its diphenhydramine.
- The pre/post NSAID question is switched on; the pseudoephedrine question is an optional extra.

Credits: cases by Prof. Chung-Yu Chen (陳崇鈺), Kaohsiung Medical University; game by Nattasit Rattanaphanit
(ณัฐสิทธิ์ รัตนพาณิชย์). Course use only; see `LICENSE.md` on `main`.

## `mk_d2.py` — Case D preview "D2" (from 11 Nov 2026)

**Dropped on 11 Nov 2026** (it still felt like the same game). The page `main:preview-d/` was deleted and
`rebuild_cd.sh` no longer builds it; the files stay here for reference. To build it by hand:
`python3 mk_d2.py site/case-d/index.html site/preview-d/index.html`.

Students said the three cases feel the same. `mk_d2.py site/case-d/index.html site/preview-d/index.html` (run by
`rebuild_cd.sh`) makes a different Case D from the built one; copy it to `main:preview-d/index.html` (unlisted). The
live Case D is not touched. The preview has its own saves (`phd_lee2_*`), is never locked and sends no results.
The pre/post test and the professor's content stay. Steps, added one by one:

1. (done) Pre-test first; a short prologue that ends on coughing behind the door; chapter 1 opens with the
   breathlessness scene and the hands-on inhaler lesson (it used to be in chapter 4); no intro cards or tutorial lines.
2. (done) Teach-back in place of the myth boss (`cd/d2_teachback.js`): Uncle Lee shows the blue inhaler with the
   spacer again and the student stops him at the 3 wrong steps (drawn from 5); then he reads out his memo and the
   student circles the wrong lines (the old myths, mixed with 3 right lines) and picks the correction for each one
   caught. A wrong line left uncircled stays alive (q -1) and can still be fixed in the closing summary.
   `D2_MISS=1` makes the test miss one of each.
3. (done) Chapter 3 has no contradiction duel (it plays the same in Cases A and C): the student's finds are laid out
   one by one and he owns up, with the same admissions and the same problems revealed; the heart lock stays.

Dropped on 11 Nov (they would feel like the same game again): timeline of the night he fell, prescriber map,
variable ending.

Test: `D2=1 CASE=d GAME_URL=http://localhost:8110/preview-d/?class=ph2026a python3 test_case.py zh practice`.

## `ghost/` — Case D "Blackout Night" (prototype, 10 Nov 2026)

**Dropped on 10 Nov 2026**; the page `main:ghost-d/` was deleted on 11 Nov. The file stays here for reference.

`ghost/index.html` is a stand-alone escape-room prototype of Case D (one room, three knowledge locks, a ghost that
pressures and hints). It is not built from the engine: copy it to `main:ghost-d/index.html`. It is not linked from the
case chooser, uses no server and saves nothing.

## `life/` — "Seven Days of Uncle Lee" (new game, from 11 Nov 2026)

A separate, small game: the player IS Uncle Lee for a week (one day per sitting). It is about feeling an old man's
life, not about teaching the home visit; the pharmacist's visit is planned for day 4. Thai only for now. No build:
copy the folder `life/` to `main:uncle-lee/` (unlisted). Day 1 (Tuesday) is done. The story is invented on purpose
(not from the course materials): his late wife Xiulan, Ah-Mei on the 2nd floor who phones every morning except after
a night shift, and the nightly "daily report" to his wife that always ends "nothing to report".

- Pictures: painted-look images made with Canva's image tool, in `life/img/*.jpg` (dawn, morning, pet, noon, dusk,
  night, corridor, stairs, pot, radio, dinner2, dinner1, pills). Since 12 Nov they are the real pictures, 1024 px on the long side (fetched from
  the owner's Canva account through her own browser, then re-saved as JPEG; rooms square, close-ups 4:3).
  Hotspot positions on the morning picture are in `HS` (percent of the picture) and need a check with the real file.
- Life in still pictures: slow camera drift per picture (`CAM`), dissolves between pictures (`show`), overlays
  (`fx`: sun, dust, heat, lamp), a first-person walk that zooms into the corridor/stairs picture while the button
  is held (`walk`), close-up cards with their own drift, steam, blur-to-focus.
- Days 1-4 are done (12 Nov 2026): Tuesday (nobody phones), Wednesday (Ah-Mei phones; the clinic; she walks the dog),
  Thursday (he sleeps through the radio, forgets again, falls in the bathroom at night and tells nobody), Friday (the
  pharmacists' visit seen from his side: the student kneels to his eye level, asks what he hopes for, lays out the 13
  bags, explains the green inhaler as "the night sentry"; he may or may not tell about the fall; he dances). Each day
  ends with the report to his wife; only Friday's ends "not normal". Days 5-7 are not written yet.
  Progress and each day's choices are kept in localStorage `lee7v1` (`P`); later days read earlier choices.
  More pictures: phone, clinic, drawer, street, corridor_night, floor, door, kneel, bags, chart, dance (placeholders too).
- Day 4 follows the home-visit game (Case D) step by step, seen from the bed (12 Nov): a wrong first move (the
  student talks to Ah-Mei about him), the right one (kneels, ID, purpose, time, asks leave, shoes), the interview
  (answers that stay locked until trust is high enough: `trust()`, `answer()` with `need`), a blaming "why" and its
  repair, "what do you hope for", looking round the room with permission (he can refuse), the 13 bags, the inhalers
  (spacer for the blue one; the soft-mist one: turn, open, press as the breath in begins), teach-back (he does it with
  no prompts; a mistake is taken as the teacher's), the secret, and the closing summary said back by the patient.
- More than "hold": `rub` (turn the base), `flick` (open/close the cap, put the chopsticks away), `shake`, `tapPic`,
  `lens` (old eyes: a clear circle follows the finger over a blurred picture), `breathPress` (press as the breath in
  begins), `ringGame` (answer on the second ring), `tapPills`, `holdFail`. All work on the close-up picture.
- 20 more pictures for sub-scenes (inhalers, photo, bill, leash, amei, doctor, dumplings, yellow, ceiling, intro,
  talkover, drawerask, resp_closed, resp_open, resp_demo, spacer, potfound, teachback, amei_cry, goodbye).
- All seven days are written (12 Nov): Saturday (fewer pills; the student phones with the doctors' answers; he may
  phone to tell about the fall; small pot, air-con, down to the 2nd floor), Sunday (he fills the pill box himself;
  Ah-Mei's reason for phoning every morning; the drawer is cleared; down to the front door), Monday (four floors, the
  street, soy milk, the bench, the whole song). Monday's report ends "normal" again, and now it is true. Then a short
  letter to the student and three closing lines for the player (`finale`).
- Moving is different each time: `walk` (hold; day 1 corridor), `steps` (left/right taps on the stairs; wrong foot =
  stumble, too quick = out of breath; `from`/`limit` for one floor at a time), `feel` (night: drag a hand along the
  wall, slowly), `rush` (day 4: tap fast, the breath runs out).
- 5 more pictures: exitdoor, outside, bench, fillbox, drawer_clean (49 in all, still placeholders).
- 12 Nov, after the first play-through on a phone: (1) the day-end buttons stayed clickable, invisibly, over the next
  day's text (a child with pointer-events:auto inside a hidden parent), so a tap to continue restarted or reloaded
  the game: they are now removed on click; (2) the ending shows one thing at a time (report, letter, three lines);
  (3) from Case D: the wall calendar full of circled appointments (day 1 he circles Wednesday; day 4 the student
  reads it as "the days you got out to meet people"; day 6 he circles only Friday) and the supplement bought in
  secret and kept in the biscuit tin (day 2; found with permission on day 4; day 6 he folds the flyers into a boat);
  (4) pictures redone: `kneel` (natural pose), and `radio`, `chart`, `bags` with the soft-mist inhaler drawn properly;
  new `calendar`, `tin`.
- 12 Nov, pictures matched to scenes: Lee's own hands on the soft-mist inhaler after the visit (`lee_resp_closed`,
  `lee_resp_open`; `resp_closed`/`resp_open` removed), the student listening without an inhaler in hand (`listen`,
  `listen2`), the right pill-box compartments for each day (`pills_am`, `pills_tue`, `pills_thu`, `pills_check`;
  `pills` removed), morning stairs (`stairs_am`, `stairs_am_dog`), the small pot, Ah-Mei at dinner (`dinner_amei`).
- 12 Nov, the wife thread (Xiulan) made stronger, five threads: (1) she used to look after his medicines (her
  circles on the calendar, she answered the doctor for him, her old hand-labelled bag in the drawer `oldbag`, the
  student's "what do you hope for" is the first such question since her, Sunday's pill box she filled for 40 years);
  (2) answering on the second ring was her habit (told on day 6); (3) from day 4 the nightly report gets a reply in
  her handwriting (`reportCard(..., reply)`, blue ink, font Charmonman); day 6's reply depends on (5); (4) day 7's
  dance: the kitchen of their young years (`kitchen_young`), she holds out her hand, they dance (`dance_young`), back
  to now with the dog; (5) her slippers and apron by the door (`slippers`, hotspot from day 1); on day 6 he keeps
  them or boxes them (`S.slip`), which shows in the report.
- 12 Nov, the story now follows the case document (`life_mom.py`, applied once): Ah-Mei is Lee's WIFE (born 1981,
  from mainland China, shift worker at the Gangshan Veterans Home, home a few days a week, 48 years younger, they
  quarrel at times; she calls him เหล่าหลี่), as in Case D. Xiulan is gone. The one he misses is his MOTHER in Qingdao,
  left when he was conscripted at 15 (1948); he went back in 1988, nine years too late, and heard she had set a bowl
  for him every night (so he sets one for Ah-Mei). The nightly report is to his mother (a notebook kept since Hainan,
  when letters could not cross); replies from day 4 are in her voice. The wife thread now: Ah-Mei has done his pills
  for 17 years; her first sun-and-moon packet started their first quarrel (`oldbag`, echoed by the student's chart);
  day 6 she tells why she phones (her father died in Henan before she got back) and the second-ring habit is theirs;
  day 6 night he may hand her the notebook (`S.book`), and then day 6's reply is in her hand. Day 7: the yangge dance
  with his mother in the Qingdao courtyard (`yard_mom`, `yangge_mom`), Ah-Mei arriving at the bus stop after her
  night shift. New `photo`: the 2005 wedding photo (he 72, she 24). The dog is เจ้าดำ, as in Case D.
- 12 Nov evening, review and bug test (all branches on phone/tablet/desktop, each day started fresh from the title,
  every gesture at real speed with mouse and touch): (1) on short phones the diary page and the text panel were
  centred with no way to scroll to their tops: now safe-centred and scrollable, the diary scrolls to its buttons,
  and below 700 px height the picture is a little smaller; (2) a replayed day used the money of the latest day: now
  the money the day really started with (`newDay`); (3) Monday is pension day (+NT$ 500), so he is never buying soy
  milk with NT$ 0; (4) the wedding photo on the wall of the room pictures (morning, noon, dawn, night, pet, dance,
  dusk = title, amei, door) now shows Lee at 72 and Ah-Mei at 24, pasted into the old frame and matched to each
  picture's light; (5) the top bar stays on one line on narrow phones.
- 12 Nov night, tightened from about 51 to about 35 minutes (measured by `life_tools/vt.py`: plays all 7 days in fast
  mode and adds up the waits, the reading time at 16 Thai characters a second, choices and gestures; day 4 17.8 ->
  10.5 min). Shorter gaps between lines (320/450 ms), dissolves and fades capped at 1.8 s, faster report cards;
  repeated or explanatory lines merged or cut (`life_tools/trim*.py`, applied once); day 4 lost the room-tidying
  choices, the "how long have you lived here" question, the look at the inhaler shelf and the blue-inhaler item in the
  say-back; day 6 has no morning inhaler routine; fewer stair taps. Every Case D step and every wife/mother beat is
  still there. `life_tools/play4.py` (all branches, three screen sizes) and `gest.py` (every gesture, mouse and touch)
  are the regression tests.
- 12 Nov, later still: the owner played it on an iPhone and found the tightened version too fast ("no time to let
  a line sink in"), so the tightening above is UNDONE: text and timings are the pre-trim ones again (about 50 min;
  `life_tools/trim*.py` are kept only as a record). New: (1) pause and resume: every tap, choice, gesture result and
  random draw of the day goes through `io()` / `rnd()` into a log saved in localStorage `lee7run2`; "continue" on the
  title replays the log instantly (`FF()`: no waits, no sound) and play carries on from that line. A ⏸ button in
  the top bar says so. `?fast=1&rec=1` records in test mode (`life_tools/resume.py`). (2) the day-end page no longer
  scrolls by itself after the buttons appear (it mis-aimed taps) and has no "replay this day" button (days are chosen
  on the title). (3) iPhone Safari let text and choices overlap: `#txt,#acts{flex:none}`, and when the panel would
  overflow the picture shrinks (`#app.tight`, set by `fit()`). Not verified on real WebKit here.
- Sound is made in code. `?fast=1` runs without waits (tests); `window.__pick` / `window.__order` choose answers
  and the order of things tapped in the morning.

## `mk_open_d.py` — Case D on a separate open page (12 Nov 2026)

`main:case-d-open/` is the live Case D with one change: it ignores the instructor's "closed" switch, so it can be
played while `case-d/` and the chooser still show Case D as closed. Same published texts/questions, same class links
(`case-d-open/?class=...`), results go to the teacher server as usual. Not linked from anywhere. Rebuild it after any
change to Case D: `python3 mk_open_d.py <main>/case-d/index.html <main>/case-d-open/index.html`. Delete the folder
to close it.

### Script v6.1 (12 Nov 2026)
The whole text of `life/index.html` was replaced with the user's rewritten script (`life_tools/v6/script_v6_1.md`,
with its director's guide). Patches used, one per day: `life_tools/v6/v6_d*.py` (plain `sub(old,new)`).
Besides wording: day 1 dog no longer gets salted egg; day 3 report no longer strikes the fall line; day 5 the
"call the student" choice is always offered, air-con can be left off (`S.ac`), the player holds to wait for the dog on
floor 2; day 6 apology for the sun-and-moon packet; day 7 hold to wait at the lamp post, the dance is seated
(yard_mom -> amei_cry, no yangge_mom/dance picture), new letter, and a closing picture where the telephone rings and
the player taps it (no button; a small hint after ~10 s). The three closing lines ("for you it was one hour...")
are gone, as in the script. Saved-run key is now `lee7run3`. Pharmacy wording on day 4 is more cautious and still
needs the instructor's check. Not done from the guide: a reduced-motion switch, a dedicated seated-dance picture.

### Getting up, progress bars, calm mode, three pictures (13 Nov 2026)
- `heave()` replaces the plain hold for getting out of bed (and for getting up from the bathroom floor): holding
  lifts him while strength (ring on the button) lasts ~1.2 s; then the arm gives way and he sinks; letting go refills
  strength while he sinks slowly. The dawn picture brightens with progress. `rise(ms)` sets how heavy the day is.
- Every hold / walk / stairs / wall-feel / rush control now shows its hint and a progress bar ABOVE the button
  (`MT()`, `mt()`), because a finger covered the ring. Walk and rush also show breath there.
- Calm mode (`CALM`, `setCalm`, key `lee7calm`, button in the pause screen; default follows prefers-reduced-motion):
  no camera drift, bob, shake or looping animations, short fades.
- New pictures: `hands` (day 7 seated dance), `sway` (day 4 ten seconds), `letter` (closing picture).
  Canva media: hands MAHauD-JYos, sway MAHauPd6i78, letter MAHauLh6rvM. `dance.jpg`, `yangge_mom.jpg` are unused.
- Saved-run key is now `lee7run4`. The instructor check of pharmacy wording was waived by the owner (she is the author).

### Recorded sounds (13 Nov 2026)
`life/snd/*.mp3` are loaded at the first tap (`SMP`, `smp()`); each sound falls back to the old synthesised one if
its file is missing. Made with the owner's ElevenLabs sound-effects (flow "Uncle Lee game sounds"), fetched through
her browser, trimmed with ffmpeg (mono, 96k). Present: `bark` (first two barks of a 4 s take), `pant` (one wheezy
breath, played about once a second when breath is low while walking / on stairs / rushing). Still missing, so still
synthesised: `cough`, `grunt` (the free queue was busy) — drop the files in and they are used, no code change.

### Tester round, 13 Nov 2026 (later)
- Green inhaler every morning is now two full puffs: turn, open, press, CLOSE, turn, open, press, close (the cap must
  be closed before the base is turned again).
- `heave()` slowed (strength lasts 2.4 s, refills in 1.6 s); the button sits at the side, with two tall bars
  ("ลุก" body, "แรง" strength) beside it instead of a spinning ring.
- Trust hearts (day 4) sit on a second line under the HUD, so the pause button stays on screen.
- "อ่านบันทึกย้อนหลัง" on the title page: every night's report is kept in `P.rep[day]` and shown in `#arch`.
- Ending: the caption now says it is the next Tuesday 07:00, the tap answers the call, two spoken lines follow, and the
  three closing lines are back. Soy-milk seller speaks as a man. New picture `busstop` (Canva MAHauSPLp2o).
- Saved-run key `lee7run5`. Cough and grunt are still synthesised (ElevenLabs free queue busy twice).

### Audit of pictures, systems and sound (13 Nov 2026, night)
Sounds (`life/snd/`), all loaded at first tap with a synthesised fallback:
- From the ESC-50 set (github.com/karolpiczak/ESC-50), only clips marked CC0 there, taken from freesound.org:
  cough = 3-146873-A "Male sick cough"; knock = 1-52290-A "door knock.wav"; gulp = 3-145387-A "SwallowingLiquid.aif";
  tick = 2-131943-A "Wind up clock with twin bell alarm"; drip = 3-166326-A "Water_dripping_echoing.wav";
  birds = 4-223127-A "general birdsong.wav"; creak = 5-173568-A "creaking door.wav". Trimmed with ffmpeg, mono.
- From the owner's ElevenLabs: bark, pant. `grunt` is still missing (free queue busy three times).
- `amb(name, vol)` loops a room sound: clock while he waits by the telephone (day 1, every `ringGame`, the closing
  picture), dripping tap on the bathroom floor (day 3), birds outside (day 7). `ambOff()` at every new day.
- Telephone bell is now two struck gongs (still synthesised). Pills are swallowed with `gulp`, not a beep.
Pictures: all 68 checked against the text. Changed: `pills_am` (clear box, Canva MAHaucx9ZWo). Text changed to fit
its picture: day-2 stairs (he carries a cloth bag). Known and left: the nine visit pictures (intro, kneel, listen,
listen2, drawerask, talkover, teachback, resp_demo, goodbye) show a different door/radio from the room pictures.
Systems: pictures are now loaded per day (`preload`) instead of all 68 (10 MB) at the title; day-1 teaser no longer
says he knows about Friday; floating hearts removed from the last dance; three questions to think about are added to
the notebook once day 7 is done. Saved-run key `lee7run6`.

### Grunt sound (13 Nov 2026, evening)
`life/snd/grunt.mp3` now exists (played by `heave()` at every press; no code change). From the owner's ElevenLabs
(flow "Uncle Lee game sounds", one 20 s take holding 12 grunts); the file is grunt no. 11 of that take
(14.68-15.32 s), mono, 96k, peak -1.5 dB. Not yet listened to by anyone. The other grunts start at about 0.4, 1.7,
3.1, 4.6, 5.9, 7.0, 8.8, 9.9, 10.8, 12.0 and 18.0 s if another one fits better.

### Sound levels and four more recorded sounds (13 Nov 2026, late evening)
Levels (no file was re-encoded; only the gains in `life/index.html` changed). Bark and pant were about 10 dB louder
than everything else, the clock and the dripping tap the quietest: bark .6 -> .35, pant x .6, cough .75 -> 1.5,
knock .8 -> 1.3, creak .5 -> .9, gulp .55 -> .9, clock .4/.45 -> .7/.8, drip .5 -> .9, birds .35 -> .45.
New files from the owner's ElevenLabs (same flow), each with the old synthesised sound as fallback:
- `ring` (`sfx.ring`, gain .55): one 1 s trill of a mechanical telephone bell (second take; the first was a 0.4 s ding).
- `thud` (`sfx.thud`, .9): the fall in the bathroom, 0.27-1.02 s of a 2 s take.
- `puff` (`sfx.puff`, .5): the soft-mist inhaler, first 0.5 s of a 1 s take, raised 11 dB.
- `step` (`sfx.step`, .4): one slipper step, 1.50-1.88 s of a 2 s take; played at a slightly random speed.
Checked: all 14 files decode and play in Chromium over http (they never load under `file://`, so `play4.py` and
`gest.py` do not exercise them). Nobody has listened to any of these yet. No change to the order of taps, so the
saved-run key stays `lee7run6`.

### The radio tune (13 Nov 2026, night)
The game has no background score and should not get one; its only music is the mother's tune (`TUNE`, an original
little waltz, about 20 s) from the radio at four o'clock. `playTune(o)` now plays it as a bowed string through an old
radio speaker instead of plain triangle beeps: a sawtooth voice that slides between notes, late vibrato, a nasal peak
at 1150 Hz, a band that widens with `o.clear` (0 = badly tuned: narrow and crackly; 1 = clear), plus crackle.
- Each of the six times is different: day 1 `{clear:0,vol:.6}` with more hiss under it, day 4 `.2`, day 5 `.35`,
  day 6 with Ah-Mei `.6`, day 7 `.8` when she switches it on, then `{clear:1,vol:1,twice:1}` for the dance: the whole
  song twice through, the second time with a low octave under it.
- `tuneOff(sec)` fades the tune; `ramp(staticG,0,t)` (the radio going quiet) now calls it, and a new `playTune` fades
  the one before. Before, a tune rang on after its scene.
- Ending: after the two spoken lines the first eight notes come back once, slower, with no radio
  (`{dry:1,vol:.7,to:8,slow:1.3}`), while the picture fades.
No taps were added or moved, so the saved-run key stays `lee7run6`. Rendered offline to check level and pitch
(first notes 330/392/440/524 Hz); previews were sent to the owner. Still synthesised: a real instrument would need a
player or a music tool (the connected ElevenLabs has no music).

### Script revision after a reader's review (13 Nov 2026, night)
Asked for by the owner after a review "as a reader". 44 text changes across all seven days; no scene, choice,
gesture, picture or pharmacy fact was added or removed. Full before/after list: `life_tools/script_changes_1113.md`.
- Fewer closing epigrams and similes; lines where Uncle Lee explains his own feelings after the picture has already
  shown them are cut or shortened.
- The author's voice is out of the narration ("without knowing it was dangerous", "I do not know yet").
- Friday: about ten "he did not say X, he said Y" comments on the student are down to the few that carry weight.
- Monday no longer fixes everything: he needs a count of four to get up, rests five times on the way back up, the hip
  still hurts and the diabetes medicine is still to be discussed with the doctor on Wednesday (two new lines).
- Closing captions: the third line is gone. First line of the game: woken before the bugle for 73 years (was 68;
  he has been a soldier since fifteen).
Twelve lines were removed, so the order of taps changed: saved-run key is now `lee7run7` (a player in the middle of
a day starts that day again; finished days are kept). `resume.py` uses the new key.

### Interface and game-system changes after the three-view review (14 Nov 2026)
From the art reviewer's and the player's findings; pictures themselves are a separate job (see handoff).
- "Tap to go on" is 15 px, bold and darker (#9c4526 on the cream panel); the pause button and the seven day buttons
  are 40 px. Pinch-zoom is allowed again (the viewport no longer forbids it; `touch-action:manipulation` stays).
- Title screen: days open one at a time (day n needs day n-1 finished; finished days stay open). `?all=1` opens
  every day, for teachers and demos; `?fast=1` does too, so the test scripts are unchanged. Under the start button the
  length of the chosen day is shown (`MINS`, estimated from the amount of text, not measured: 12, 8, 6, 20, 6, 7,
  8 minutes) with a note on Friday that one can stop halfway and come back. Hint for iPhone silent mode.
- Pause panel: a sound on/off button (`setMute`, key `lee7mute`, sets `master.gain`).
- Keyboard: Space or Enter = tap to go on; 1-9 = pick a choice. Gestures still need a pointer.
- Credits page behind a link on the title screen (design and development, case source, AI-made pictures from Canva,
  sounds from ElevenLabs and ESC-50 CC0 clips, fonts), wording taken from `LICENSE.md`. No e-mail address on it.
- `#txt` is `aria-live="polite"`; pause and day buttons have labels. Pictures still have no alt text.
Not changed: Thai is still the only language; Friday is as long as before.
Checked: play4 (15 runs, no errors), resume (6 cases), and a manual pass on a 360x640 screen.

### Pictures made consistent (14 Nov 2026, early morning)
Method: each current picture was imported into the owner's Canva from the public site (`upload-asset-from-url`),
then `generate-image` was asked to edit it with reference pictures (keep everything, change one thing). Files were
taken from the Canva media pages in the owner's Chrome and unpacked like before. Canva gives 800 px for square
pictures there, so the square ones are 800 px enlarged to 1024.
- Dog: `leash`, `stairs`, `stairs_am_dog`, `outside` now show the same all-black, floppy-eared dog as the room
  pictures (reference `pet`). In `stairs` the dog now sits.
- Pill box: `fillbox` and `chart` now show the clear box with two rows of seven, as in `pills_tue`, `pills_thu`,
  `pills_check`. (The review first said these were 7-slot and 4-slot boxes; at full size they are the same 2x7 box.)
- Home visit: `intro`, `kneel`, `listen`, `listen2`, `drawerask`, `talkover`, `teachback`, `resp_demo`, `goodbye`
  now take place in Uncle Lee's room as in `door` (wedding photo, calendar, shelf with the radio, red telephone, fan,
  dark door, green blanket) with the same dog. People and poses were kept; faces changed slightly. The new set came
  out darker, so a gamma of 0.82 was applied to sit next to `door`. `goodbye` opens onto a dim corridor, not a garden.
- Canva ids of the new pictures: leash MAHa0MJtDpo, stairs MAHa0OpQwq8, stairs_am_dog MAHa0ESI-ek, outside
  MAHa0EC4XxA, fillbox MAHa0Oqdyto, chart MAHa0E78G7c, kneel MAHa0AbGuVg, intro MAHa0DzMTb8, listen MAHa0Jp7ukY,
  listen2 MAHa0Dm6OHM, drawerask MAHa0JaqRMc, talkover MAHa0LirZjg, teachback MAHa0Dwe-6I, resp_demo MAHa0erzCBU,
  goodbye MAHa0ZYUtKI. The old pictures are in git history (before commit "consistent dog and pill box pictures").
- Limits met: Canva image generation cools down to about one picture every ten minutes after the first five;
  Chrome allows one automatic download per tab, so the second file was saved from a new tab.
Not done: `letter` (the desk differs from `phone`), Ah-Mei's age in `amei_cry`, mixed points of view.


## Uncle Lee — "Four Floors" redesign (16 Nov 2026)
New three-day game built around the dog, published separately at `four-floors/` on `main` (source: `floors/`). The seven-day game in `life/` / `uncle-lee/` is unchanged.
`floors/index.html` is generated: `life_tools/build_floors.py` takes `life/index.html`, removes the seven day scripts, and inserts `life_tools/floors_days.js` (the three days) and `life_tools/sfx_extra.js`. Edit those, rebuild, then run `life_tools/floors_test.py`.
Nine pictures were made with ChatGPT (method in `UNCLE_LEE_HANDOFF.md`). Sound changes: no clock tick while waiting for the phone, no grunt sample, slower night walk, quieter drip and birds.

### Case C mini-games after three classes (17 Nov 2026)
Data: 129 Case C records, classes of 9, 12 and 16 Nov. The 9 Nov fixes worked for the height game (clean first try
11/31 -> 27/30 -> 15/17) and for "forgot to recheck" (18 -> 7 -> 4), but in the hypo game the mistakes moved:
"rechecked too soon" (7 -> 11 -> 13) and "too much sugar" (14 -> 10 -> 15 of 25), usually together. Cause: the only way
to let time pass was a small grey "wait 15 min" button under the clock, so students gave sugar, tapped the meter at
once, saw 60 and gave more (up to 163 g). In the Fosamax game the commonest "errors" were `tooStrict` (said Wait to
plain water / sitting / walking, about half of students) and `dry` (tapped the tablet before any water).
Changes in `cd/c_games.js` (first applied with `cd/fix_games_17nov.py`, whose `strict` parts were then taken out by hand):
- Hypo: once sugar is given a card in the middle asks "how long until you recheck?" with 5 / 15 / 30 min. The wait is
  now the student's decision: 5 then meter = `tooSoon` (reads 62), 30 = new `tooLong`, 15 = fine; waits add up.
  Tapping the meter before any wait is no longer an error (she says the reading has not moved; the card glows).
  The step list moves on to "wait" as soon as 15 g is in (it used to keep saying "give sugar"). A double tap on the
  juice within 0.7 s counts once.
- Fosamax: tapping the tablet with an empty glass no longer swallows it dry: she picks it up and asks what to take it
  with (`dry` cannot happen any more; the label stays for old records). `tooStrict` stays an error and 30 min stays
  an error (`tooLong`): the owner's decision, 17 Nov (a first version that made `tooStrict` a tip was live for ~20 min).
- Nothing here changes score, rank or ending (the mini-game results are only recorded).
Tests: `hypo_test.py`, `test_case.py` (selector `#cgWaitBox button[data-m="15"]`).

### Case D: story tied to Four Floors, easier chapter 4 (17 Nov 2026)
Case D had no student data yet; these changes come from reading the code and from what happened in Case C.
All of it is in `cd/mk_dease.py` (run by `rebuild_cd.sh` after `mk_dlite.py`) and `cd/d_isim.js`.
- Story (the dog only; the facts of the course document are untouched): Ah-Mei brought Blackie eight years ago; he used
  to go down with Lee every morning and now the boy in 406 takes him on the days Lee cannot manage the stairs (the old
  line said "every morning", against "some mornings" in the profile); the first time the student asks about the dog he
  brings the red lead to the student; Lee's hope adds walking Blackie down himself (mentor's note too); on the night
  of the fall Blackie lay beside him; the good ending says "down the four floors to the park myself".
- Four Floors: the results page ends with its closing line and a link; the title page shows a gold link under the logo
  once the case has been finished on that device (`phd_lee_cleared`). Link: `../four-floors/?lang=zh|th` (English
  players get the Chinese version; the game has no English). The results page is engine code merged from Case A, so
  the band is added after `results()` has drawn (a change inside its template is lost in the merge: conflicts take
  the engine side).
- Med bags: every mission used to show all 20 medicines as 20 small cards (unreadable on a phone: 102 x 46 px a card).
  Now `bagOverview()` shows the four bags once (names and classes, nothing to answer), then each mission lays out six
  large cards: its two answers and four near misses (`MR_SHORT`), like the red-basket mission. Scoring is unchanged.
- Inhaler simulator: tapping the canister / dose button with the mouthpiece in the mouth and no breath started now
  asks "when do you press?" (press first, then breathe = the real `early` mistake; start a slow breath and press
  together = starts the breath and presses). Presses away from the mouth, before the spacer is fitted, or with the
  cap on never fire and are never scored (`air`, `noSpacer`, `capOn` cannot happen any more; labels stay for old
  records). Press window in the 7 s breath: practice 4.5 s (was 3.5; Respimat 5.0, was 4.0), exam 3.5 / 4.0.
- Settings: patience 10 -> 13 (max 17, as Case C), visit time 60 -> 70 min (title and Pilly's line say 70).
Tests: `inhwhen_test.py` (new), `inhscore_test.py`, `CASE=d test_case.py th|zh practice` (clicks `#bagGo`).

### Case D inhaler game: put the steps in order (17 Nov 2026, same day, owner's request)
The hands-on simulator had two kinds of controls at once (labels on the picture and breathing buttons) and the owner
still could not tell where to look. Now `inhSim()` runs in order mode (`INH.order=true` in `cd/d_isim.js`):
- eight shuffled step cards per inhaler (`ORD_CARDS`); a tap puts a card into the first empty place, a tap on a placed
  card takes it back and leaves its place empty; `▶` plays the picture in exactly that order (`orderMode()` → `play()`),
  so a wrong order shows its consequence (press before the breath = cough, and so on); `⏩` skips the animation.
- correct orders are in `ORD_VALID` (cap/shake either way round; with the spacer, shaking before or after fitting it).
- score, still out of 8 per inhaler and first try only: the steps that sit in the right relative order (longest common
  subsequence with the closest correct order); a hint (places the next right card, or takes back the wrong ones) costs
  a point. Results keep the same shape (`S.inh.sc`, `inhSim` log events, now with `mode:'order'` and `order:[...]`).
- Respimat's second puff is not acted out: the summary says the whole routine is done twice.
- The hands-on code is still in the file (`INH.order=false`); `inhscore_test.py` and `inhwhen_test.py` test it that
  way. New test: `inhorder_test.py`. `test_case.py` places a correct order.
- 18 Nov 2026, owner's report (green inhaler: closed the cap before the breath-hold, reordered, and the card still said
  the cap step was wrong): the summary used to show the FIRST order's checklist on every try, so a correct second order
  still carried the first one's cross, and a misplaced step read as a step not done ("cap not closed", "no
  breath-hold"). Now the card speaks about this order only: "in the wrong place: …" plus the correct order; the score
  that counts (first order) is stated apart. New error words `holdOrder` and `noPress` (the latter had no text: an
  order with "breathe in" not followed by "press" showed an empty message). `inhorder_test.py` plays 40 random orders
  per inhaler to the end.
- 18 Nov 2026, the Four Floors link (owner: the gold pill floated on the title page and did not read as another game):
  now one card in both places (`floorsCard()` in `cd/mk_dease.py`): dark card with a gold rim, the picture
  `../four-floors/img/leash.jpg`, a "Secret game unlocked!" tag, the name, "this time you are Uncle Lee…", and
  "for a free moment · not scored". Title page: right of the logo, once `phd_lee_cleared` is set. Results page: a row
  above the buttons, with the closing line.
  Same day: the card pulses (`fpulse`: grows and shrinks with a glow every 1.5 s; 6% on the title page, 2% in the
  results row so it stays inside the panel; off under `prefers-reduced-motion`).

### Case D, 21 Nov 2026 (owner's play-through)
- Mission 1/4 (red basket, `cd/d_acb.js`): the explanation says the tiotropium in Spiolto is anticholinergic too, yet
  Spiolto in the basket was marked wrong. Now Spiolto is neither required nor an error (`ACB_OKAY`): its card always
  gets a blue note (anticholinergic, counts toward the burden, but inhaled and needed for COPD: keep it, watch urine
  flow). The question says what is asked: the 2 oral, sedating, strongly anticholinergic medicines Beers says to avoid.
  The written explanation (`mk_dease.py` 3c) says why Spiolto is not one of the two. Checked against the AGS Beers
  lists as summarised by MSD Manual and Drugs.com: first-generation antihistamines (diphenhydramine, triprolidine) are
  listed; inhaled tiotropium is not named there (neither listed nor expressly excluded).
- Inhaler order game: every step card has a picture (`ordScene(dev,key)` in `cd/d_isim.js`), composed from the same
  drawings the animation uses (the face, the three devices) frozen in that step's state, plus arrows. Layout: 4 x 2
  picture tiles; a placed tile stays in place, dimmed, with its number (tap it again to take it back); the order
  strip below shows the eight places with small pictures. Ids inside the pictures get a `th_` prefix because the big
  animation SVG is `display:none` while the cards show, and a gradient found in a hidden SVG does not paint.
- Same day, second round (owner): (1) with the blue inhaler and the Respimat, "start a slow deep breath in" and
  "press" were two cards, so a student who put press first while meaning "together" was marked wrong. They are one
  card now (`pressin`: start a slow, deep breath in and press at the same moment); it stands for two checklist steps
  (`ORD_CK`), so each inhaler is still out of 8. The spacer keeps press and breathe apart (press, then breathe).
  (2) Decoys (`ORD_DECOY`): two cards per inhaler that are not part of the routine; the board has one place per real
  step (7, 8, 7), the pool has two more. Blue: "press the dose first, then start to breathe in" (Uncle Lee's way,
  `early`) and "breathe in fast and hard" (`fast`). Spacer: "press twice in a row" (`twoPuff`), "fast and hard".
  Respimat: "shake it 4–5 times" (`respShake`: a Respimat is not shaken) and "fast and hard". A decoy on the board
  pushes a real step out; the summary lists decoys used, steps left out and steps in the wrong place separately.
  Pool grid is 5 x 2 now.

### Audit of Case D and Four Floors (21 Nov 2026, owner: "check every bug and system, strictly")
What was run (scripts in the repo unless noted): the in-page static audit of Case D (every text key, language
triple, picture, sound, medicine, problem and mission id); full plays of Case D as a careful student (zh desktop
with a reload at six points, th phone, en phone in first-person view: all rank S, 19/19, 20 minutes left); three
careless students (`BAD=1|2|3 CASE=d python3 test_case.py …`, new); `inhorder_test.py` (30 checks), `inhscore_test.py`,
`inhwhen_test.py`; the order game's layout on 3 screens x 3 languages x 3 inhalers; Four Floors `floors_test.py` in
th and zh (every branch, three sizes, each day from the title, no untranslated text), leaving and returning mid-day,
all gestures by mouse and by touch, three days at normal speed by touch, sounds and pictures over http, and the title,
credits and end-of-day screens on four screen shapes.

Found and fixed:
- **Visit time said 70, was 60.** `mk_cases.py` merges the Case D source with the engine and keeps the engine's side
  where both changed a line, without a word. `VISIT_MIN:70` (17 Nov) was lost that way while the title page and Pilly
  said 70 minutes. `cd/mk_dease_post.py` (new, last Case D step in `rebuild_cd.sh`) puts it back on the built page
  and now **fails the build** if any line the Case D patch scripts added is missing from the built page.
- **Chapter 4 after a reload** showed the four-bags overview again in the middle of the missions. It shows only
  before the first mission now.
- **Search ended by the clock** (super magnifier pressed until the visit time is gone): Ms Yeh said "we have the
  evidence … let's hear Uncle Lee's side" with key items missing and the visit over. She now says time is up and how
  many key items were found (`mk_dease_post.py`, step 3).
- **Order game, summary card**: with a long summary (English, Respimat, decoys used) the card grew past the bench and
  its buttons with it. The card now has a maximum height and scrolls inside; the buttons stay in view (sticky). The
  order-mode summary is set a little tighter so the worst case found fits a phone without scrolling.
- **Order game, skipped animation**: every mistake raised its warning banner and buzzer at the same instant, a pile
  of banners over the summary. With "skip", no banners and no buzzers (the summary lists the mistakes); banners still
  on screen are cleared when the summary opens.
- **Four Floors on a phone held sideways**: the top of the title and of the end-of-day card was cut off, and Case D
  (played sideways) opens Four Floors in a new tab. A "turn your phone upright" screen shows on a touch screen in
  landscape under 520 px high (`build_floors.py` step 8, zh text in `floors_zh.json`); "keep playing sideways"
  dismisses it. Tablets and desktop windows never see it.
- Test harness: `vis()` used `offsetParent`, which is always null for `position:fixed`, so the bot never saw `#modal`
  and never answered a confirmation. It uses `getClientRects()` now. `BAD=1`: few questions, super magnifier, two
  wrong items per statement (ran out of time in chapter 3: rank D, bad ending). `BAD=2`: super magnifier until the
  clock is at zero in chapter 2 (rank D). `BAD=3`: chapters 1-3 well, then wrong medicines, decoy inhaler cards,
  wrong counter-arguments, a one-word summary (rank D, 19/19 shown, 0/4 missions). No script errors in any of them.

Seen, left as it is (engine-wide or the owner's call): the clock and the results page can show a negative number of
minutes after a time-out (-3); the language is not remembered across a reload; Four Floors says "three doctors,
three bags, thirteen packets" and "three nights ago" where Case D has 20 medicines from four places and the fall on
Thursday night. Not checkable from here: real phones, sound by ear, the instructor's server settings (including
whether they override the 70 minutes) and the open/closed switch.

### Case D after four classes (8 Dec 2026, owner: "fix proposals 1–4")

The owner exported the class data of Case D (111 games by 97 students, 23 Nov–7 Dec; 76 students finished; ranks S 13 · A 54 · B 8 · C 1 · D 1;
about 30 minutes of play; four written comments). No scoring bug showed in the data (the same order always got the same verdict), but three
designs cost students more than they should, and one comment reported pages that would not scroll.

- **Source and live pages were out of step.** On 1 Dec another session moved the instructor PIN out of the pages (the Cloudflare Worker checks
  it) by editing the built pages on `main` directly. A build from this branch would have put the PIN back. `mk_pin.py` (last step of
  `rebuild_cd.sh`, cases A, C and D) re-applies that change; with it the build reproduced the live pages of 1 Dec byte for byte. The local
  test copies (`site_t`, never published) get a local test code from `sync_t.sh`, and the tests type that.
- **1. Inhaler order game — the "breathe out" card.** First-try success was 35% (MDI), 68% (spacer), 28% (Respimat). The most common MDI mistake
  (25 of 79) was the card "Breathe out fully, away from the mouthpiece" placed after the hold: students read it as breathing out at the end, and
  the game then also said "breathed out into the mouthpiece". The card now reads "Before the dose: breathe out fully, away from the mouthpiece"
  (three inhalers, three languages); breathing out after the dose and the hold is no longer "into the mouthpiece" — only the missing breath out
  before the dose is noted (`cd/d_isim.js`).
- **2. Red basket (mission 1/4) — Clarinase.** 34 of 76 put Clarinase in the basket and only 31 were fully right; just before the mission Ms Yeh
  says Peace + Clarinase doubles the pseudoephedrine (harder to pass urine with BPH), and the good ending stops Clarinase. Clarinase is now, like
  Spiolto, neither required nor an error, and its card always says why (`ACB_OKAY`, `cd/d_acb.js`). The good "urine" ending named Clarinase and
  Benamine only; it now names the mission's two medicines, Benamine and Peace, with Clarinase stopped as well (`cd/mk_dlite.py`).
- **3. Pages that would not scroll.** In a simulated tablet (1180×820, 1024×768, touch) every panel that holds more than fits does scroll under a
  finger, so the report could not be reproduced here; a real iPad could not be tried. What the runs did show: the mission explanation, the steps
  of the final summary, the two-week report and the results list are longer than their panels, with nothing on screen saying so. Every such panel
  now shows a round ▼ button while there is more to see (a tap pages down, at the end ▲ goes back to the top); it works by a tap and does not
  depend on swiping (`cd/d_scrollcue.js`, added by `cd/mk_dease_post.py`).
- **4. Super magnifier and rank S.** In practice mode the search only ends when all 7 key items are found, and when the charges run out the game
  itself says to use the super magnifier; 36 of 77 finished games used it and 8 missed S for that alone. "Use no hints" is no longer a condition
  for S; the magnifier still costs 5 minutes and 80 points (`cd/mk_dease_post.py`).
- **Tests.** `d_dec8_test.py` (56 checks: card text and fit, the two breathe-out cases, basket grading, ending text, rank without the hint
  condition, the ▼ button on tablet/phone/desktop). `test_case.py`: `TABLET=1|2|3` (iPad-like touch screens) and `WATCH=1` (notes what is cut off
  or needs scrolling, and tries a real finger swipe on it).
- **Seen in the data, not changed.** The pre/post Beers question barely moved (56 → 60 of 77 right; the wrong answer is mostly loratadine).
  Testimony statement 1 draws 61 wrong presentations in 146 (mostly the hospital-B bag). eGFR, CrCl and the counselling duel are right for almost
  everyone. 24 of 77 reflections are under 10 characters (typing on a tablet). An upright tablet shows the stage small; nothing asks to turn it.
