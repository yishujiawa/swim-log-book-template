# Swim Log Book

Built by a private swim coach tired of juggling WhatsApp reports, package payments and guesswork on why a child was stuck.

It comes in **two versions**. Both are clean templates with **no student, parent or class data**.

| | **Simple app** (`index.html`) | **Claude version** (`claude-artifact/index.html`) |
|---|---|---|
| Install on phone or computer | ✅ From the GitHub Pages link | Opens inside Claude, can be added to the home screen |
| Works offline | ✅ | ✅ Device copy, syncs when back online |
| Students, schedule, packages, income | ✅ | ✅ |
| Rates, payment style, report formats | ✅ | ✅ |
| Skill tree | ✅ You tap each step yourself | ✅ The AI supervisor updates it after every report |
| Report writing | You type the lesson record and plan | Claude writes them from your notes or voice |
| AI supervisor: next steps, safety flags, drills, cues, videos | ❌ | ✅ |
| Theory: upload your coaching framework | ❌ | ✅ |
| Sync between phone and computer | ❌ One device; use backup and restore to move data | ✅ Private database on your Claude account |
| Cost | Free | Claude features use your Claude usage |

---

## Simple app: install from GitHub Pages

**Open it:** https://yishujiawa.github.io/swim-log-book-template/

**Install on iPhone:**
1. Open the link in **Safari**.
2. Tap **Share**.
3. Tap **Add to Home Screen**.

**Install on Android:**
1. Open the link in **Chrome**.
2. Tap **⋮**.
3. Tap **Install app** (or **Add to Home screen**).

**Install on a computer:**
1. Open the link in Chrome or Edge.
2. Click the install icon in the address bar.

**Your data:**
- It is saved on that device only, in that browser, and is never sent anywhere.
- Download a backup regularly (**Settings → Storage & backup**). Clearing browser data or changing phones without a backup loses the log book.
- To move to another device, restore the backup file there.

**Voice notes:** tap the microphone on your phone keyboard and speak into the notes box.

## Claude version: artifact with AI and sync

This version runs as a **Claude artifact**. It uses the artifact runtime (`window.claude.use`):

| Capability | Used for |
|---|---|
| `db` | Private cloud storage, synced across your devices. Rules: `coach/*` and `logbook/*`, owner read and write only. |
| `sample` | Report writing, term summaries and the AI supervisor. |
| `dictation` | Speaking your notes. |
| `downloads` | Backups and CSV export. |
| `user` | Identifying the signed-in coach. |

To set it up, give Claude the file `claude-artifact/index.html` and ask: *"Publish this as an artifact with db (owner-only rules for `coach` and `logbook`), sample, dictation, downloads and user capabilities."* Then open the artifact link on your phone and add it to your home screen.

---

## Features (both versions)

- **Today:** upcoming classes, logging a class, and reminders for payments, term summaries and certificate expiry.
- **Students:** profiles, groups and siblings, a waitlist, archiving instead of deleting, and a term summary every 8 classes.
- **Skills:** a skill tree by domain (floating, kicking, breath control, entries, timing) and age group, with a 4-step progression and SwimSafer stage tags.
- **Schedule:** weekly slots, conflict detection, a location book and calendar links.
- **Money:** your own rates, a choice of payment style, payment status, annual income and optional expenses, and CSV export.
- **Settings:** rates, payment style, package size, report templates, certificate reminders, and backup and restore.

## Setting up rates and payments

- **Currency:** amounts show as `$` with no country attached.
- **Rates:** none are set when you start. In **Settings → Rates & payment**, add one row per group size you teach: the number of students and the price per class. A class with more students than any row uses the largest row below it. Clear a row to remove it.
- **Payment style:**
  - *Prepaid package:* the parent pays before the package starts. Each new package is marked paid, and you're reminded to collect for the next one when a package is used up.
  - *Pay after package:* each new package starts as not paid. When it's used up, you're reminded to collect.
  - *Pay per class:* no packages. Each class is charged on its own and listed under Money until you mark it paid.
- **Package size:** set **Classes per package** to any number. You can also edit each package's price, size and paid status on its own.
- **Report formats:** set per class under Settings, with placeholders like `{{student_names}}`, `{{lesson_record}}` and `{{plan}}`.
- **Default curriculum:** `DEF_CUR` near the top of the script. It can also be edited in the Skills tab.

## For developers

- Make all changes in `claude-artifact/index.html`, then run `python3 tools/build_app.py` to regenerate the simple app (`index.html`).
- After changing any app file, bump `VERSION` in `sw.js` so installed apps pick up the update.

## Privacy

Don't commit backups (`.json`) or CSV exports to this repository. They contain student data.
