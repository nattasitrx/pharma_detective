# Pharma Detective · 藥師偵探

<p align="center">
  <img src="docs/screenshots/cases.jpg" alt="Pharma Detective case selection" width="760">
</p>

<p align="center">
  <a href="https://nattasitrx.github.io/pharma_detective/"><b>▶ Play in your browser</b></a>
  &nbsp;·&nbsp; 中文 · English · ไทย &nbsp;·&nbsp; Phone, tablet and computer
  <br><a href="https://nattasitrx.github.io/">More of my pharmacy games and tools →</a>
</p>

A detective game for pharmacy students, built on real-world home-care pharmacy practice. Each case is a home visit: students talk with an older patient, search the home for medicines and clues, check labs and prescriptions, and work out the medication problems before the visit time runs out. At the end they write up their findings, and the instructor reviews every student's answers.

## Cases

| Case | Patient |
|---|---|
| **A · The Secret of Uncle Chen** (陳伯的秘密) | A 65-year-old grocer who saw doctors 40+ times last month, takes piles of medicine and keeps getting worse. |
| **C · The Secret of Mrs. Wang** (王太太的秘密) | A 61-year-old factory worker and mother of five who stops her medicines when headaches strike, and broke her wrist in a fall this year. |
| **D · The Secret of Uncle Lee** (李伯伯的秘密) | An 88-year-old veteran living alone on a 4th floor with no lift: 93 doctor visits in a year, and inhalers he cannot quite use. |

Also in the series: **[Four Floors of Uncle Lee](https://nattasitrx.github.io/pharma_detective/four-floors/)** (สี่ชั้นของลุงหลี่), a short story game where you live three days as Uncle Lee before you meet him as a patient.

## For students

- A timed home visit with limited searches and hearts, so every question counts.
- Patient interviews, a case file with problems, evidence, medicines and labs, and a memo to finish the case.
- Three languages that can be switched at any time.
- Progress is saved online automatically, so nothing has to be downloaded and handed in.

## For instructors

- An instructor dashboard with every student's answers, scores and time, grouped by class link (`?class=…`).
- An editor to add questions, change text and settings, upload pictures and publish a custom version to a class.
- Open or close each case, and a debrief guide for the class discussion.
- Results are stored on a small Cloudflare Worker + D1 server ([`cloudflare/`](cloudflare/)). Instructor access is checked by the server, not in the game's code.

## Screenshots

| Starting a case | During the visit |
|---|---|
| <img src="docs/screenshots/start.jpg" alt="Case start screen with character selection" width="400"> | <img src="docs/screenshots/story.jpg" alt="Story scene during the home visit" width="400"> |

## Built with

Self-contained HTML pages (HTML, CSS and JavaScript, no framework) on GitHub Pages, with a Cloudflare Worker and D1 database for results and published versions.

## Credits

- Game design and development: **[Nattasit Rattanaphanit](https://nattasitrx.github.io/)** (ณัฐสิทธิ์ รัตนพาณิชย์)
- Case materials: **Prof. Chung-Yu Chen** (陳崇鈺), School of Pharmacy, Kaohsiung Medical University, adapted into the game with permission. The case content belongs to Prof. Chen.

This game is for teaching only and is not medical advice. Patient names and some story details are fictional. See [LICENSE.md](LICENSE.md) for terms of use.
