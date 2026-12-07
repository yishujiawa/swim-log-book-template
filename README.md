# Swim Log Book (template)

A single-file logbook for private swimming coaches. It tracks students, classes, prepaid packages and income, and includes an AI "supervisor" that reads each class report and suggests the next steps.

This is a clean template: it contains **no student, parent or class data**. All data is created by the coach inside the app and saved in the coach's own private storage, never in this file.

## Features

- **Today:** upcoming classes, and logging a class by voice or text. Claude turns rough notes into a parent-ready report.
- **Students:** profiles, groups and siblings, a waitlist, archiving instead of deleting, and term summaries every 8 classes.
- **Skills:** a skill tree by domain (floating, kicking, breath control, entries, timing) and age group, with a 4-step progression and SwimSafer stage tags.
  - After every report, the supervisor updates skill levels and flags safety concerns.
  - For each roadblock it suggests drills with verbal and visual cues, songs and video searches.
- **Schedule:** weekend slots, a weekly class cap, conflict detection, a location book and calendar links.
- **Money:** your own rates by number of students, a choice of payment style, payment status, annual income and optional expenses, and CSV export.
- **Theory:** upload a PDF or text coaching framework. The supervisor uses the active framework.
- **Settings:** rates, payment style, package size, report templates, certificate expiry reminders, and JSON backup and restore.

## Running it

The app is built to run as a **Claude artifact**. It uses the artifact runtime (`window.claude.use`) for:

| Capability | Used for |
|---|---|
| `db` | Private cloud storage. Rules are `coach/*` and `logbook/*`, both owner read/write only. |
| `sample` | Report writing and the supervisor (uses Claude). |
| `dictation` | Voice notes. |
| `downloads` | Backups and CSV export. |
| `user` | Identifying the signed-in coach. |

To use it:

1. In Claude, ask: *"Publish this index.html as an artifact with db (owner-only rules for `coach` and `logbook`), sample, dictation, downloads and user capabilities."*
2. Open the artifact link on your phone and add it to your home screen.

Data is also cached in the browser's `localStorage` (`swimlog-v3`), so recent data stays viewable offline.

Opened as a plain web page (for example on GitHub Pages), the layout loads, but cloud sync, AI reports and the supervisor won't work.

## Customising

- **Currency:** amounts show as `$` with no country attached, so any dollar-style currency works.
- **Rates:** none are set when you start. In **Settings → Rates & payment**, add one row per group size you teach: the number of students and the price per class. For example, 1 student at your private rate and 2 students at your sibling rate. A class with more students than any row uses the largest row below it. Clear a row to remove it.
- **Payment style:** choose one in the same section:
  - *Prepaid package:* the parent pays before the package starts. Each new package is marked paid, and you're reminded to collect for the next one when a package is used up.
  - *Pay after package:* each new package starts as not paid. When it's used up, you're reminded to collect.
  - *Pay per class:* there are no packages. Each class is charged on its own and listed under Money until you mark it paid.
- **Package size:** set **Classes per package** to any number (4, 8, 10…). You can also edit the price, size and paid status of each package on its own.
- **Default curriculum:** `DEF_CUR` near the top of the script. It can also be edited in the Skills tab.
- **Report formats:** set per group under Settings, using placeholders like `{{student_names}}`, `{{lesson_record}}` and `{{plan}}`.

## Privacy

Don't commit backups (`.json` exports) or CSV files to this repository. They contain student data.
