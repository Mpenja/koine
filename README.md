<img src="icons/icon-192.png" width="96" alt="Koine icon: a scrap of papyrus with ancient Greek capitals">

# Koine

**An Interlinear New Testament with Study Notes**

The whole New Testament in Greek, word by word, with English under every word and notes on how it can be translated. It works offline.

*Koine* (say "koy-NAY") means "common" or "shared". It's the everyday Greek that the New Testament was written in.

**Install on an iPhone:** open https://mpenja.github.io/koine/ in Safari, tap Share, then Add to Home Screen. Open it once from there while you're online, and after that it works offline.

## Who it's for

- **People learning Greek:** tap any word for its meaning, grammar and dictionary entry.
- **Pastors:** translation choices, and cautions about passages that have been used to hurt people.
- **People who doubt:** where dates, authors and events aren't settled, with more than one side given.
- **Anyone:** notes on what's useful for daily life, whatever you believe.

## What's in it

- All 27 books, 260 chapters
- About 3,800 translation notes, 650 everyday-life notes and 113 disputed questions
- A guide to Revelation: its ancient relatives, numbers, symbols and ways of reading it
- Nine other versions to compare, from the Latin Vulgate to the Berean Standard Bible
- How the text reached us, and words that changed on the way
- A place for your own notes, with backup and restore

## Please know

The notes and guide pages were drafted by Claude, an AI, and **no scholar has reviewed them**. Check anything you plan to teach against a commentary you trust. Corrections are welcome: open an issue with the verse and what's wrong.

## Your notes are yours

Notes you write stay in your own browser. They aren't sent to this repository. Clearing your browser's data erases them, so save a backup from **My notes**.

## Building it

You need Python 3.8 or later, and Node. Nothing else has to be installed.

```sh
./build.sh
```

| Folder | What's there |
|---|---|
| `app/` | The app page and fonts. `content.js` is made by the build |
| `notes/` | The notes, as plain text. Edit these |
| `data/` | The Greek text, English versions and dictionary, ready to use |
| `icons/` | The app icon |
| `site/` | The finished website and phone app. Made by the build, not stored here |
| `dist/` | Offline copies: one HTML file, and a zip. Made by the build, not stored here |
| `tests/` | Browser tests (these need Playwright and Chrome) |
| `tools/import/` | How `data/` was made. Only needed to start again from the original sources |

Every push to `main` is rebuilt, tested and put online by GitHub Pages. If a note doesn't match its Greek word, or a test fails, the live app stays as it was.

### How a note is written

```
@JHN
1.1|λογος|The Word
=word~The usual meaning. Also message, reason or account.
l:A note for people learning Greek.
p:A note for preaching.
q:A note for the honest question.
!1.5~An everyday-life note.~A question to think about?
```

The first line of a note is the verse, the Greek word without accents, and a title. Add `:2` after the word for its second appearance in the verse. The build prints `BAD` beside any note whose word it can't find.

## Credits

- **Greek text, grammar, word meanings and dictionary:** [STEPBible.org](https://github.com/STEPBible/STEPBible-Data), from work at Tyndale House, Cambridge. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Reformatted here. The dictionary is mostly Abbott-Smith.
- **Berean Standard Bible, King James and the older versions:** public domain, mostly from [scrollmapper/bible_databases](https://github.com/scrollmapper/bible_databases).
- **Typeface:** Gentium Book Plus, SIL International. [SIL Open Font License](app/GentiumBookPlus-OFL.txt).

No license has been chosen yet for the app's own code and notes.
