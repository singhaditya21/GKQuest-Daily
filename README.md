# GKQuest Daily

[Download the current edition](https://raw.githubusercontent.com/singhaditya21/GKQuest-Daily/main/latest.json) · [Daily collection runs](https://github.com/singhaditya21/GKQuest-Daily/actions/workflows/collect.yml)

The English and Hindi edition, published 29 December 2026, contains 20 news topics at five reading levels. Its 100 questions draw on 15 reports dated 25–29 December. Each date belongs to a source report. It may describe an earlier event. These are independent practice questions, with no endorsement from the sources. The launch set was prepared with AI assistance and checked against sources. It has no independent classroom assessment.

## How the daily desk works

A read-only action requests reports at 07:17, 15:17 and 21:17 India time, subject to GitHub scheduling. It also runs on changes to main and on manual dispatch. It reads the Press Information Bureau’s dated release list, ISRO announcements, NASA and FIDE feeds. It removes duplicate leads and proposes simple questions only where it finds an unambiguous term. The app never loads the raw reports or draft queue from this repository.

Editors can download the **editorial-review** artifact from a completed run for five days. It contains source metadata and suggestions for checking. A source failure is listed in the report. If all sources fail or are stale the job fails. A collection never changes the public question pack. This avoids publishing unverified stories or giving old stories a fresh date.

## Hindi coverage

Each approved card contains a level, English prompt, four pipe-separated English options, an English explanation, and a three-element Hindi list with its prompt, pipe-separated options and explanation. Write the Hindi options in the exact order of the English options, with the correct answer first in both. Keep dates, units, names and reasoning consistent. A bilingual editor should check these details before publishing. Sources and reporting dates are shared. Do not send learner information to this repository.

The compiler includes a nested hi object for every card. Its choices dictionary pairs each canonical English option with Hindi text so iPhone, iPad and Mac can shuffle answers safely. The same endpoint remains compatible with English-only clients. An English-only card can receive Hindi once. Later corrections need a new ID. The collection job prepares drafts and never bypasses review.

## Publish an edition

1. Read the original reports. Check event date, context and answer against the named source. Confirm suitability for the target age, write the question and explanation in your own words, check alternatives and avoid sensitive material. Reject a suggestion whenever confirmation is unavailable.
2. Create a dated file under `approved/` using the first edition as a template. Use a publisher-approved entry only. A story contains a short stable key, report date, topic, HTTPS source and cards. Each card contains a level, prompt, four choices separated by vertical bars with the correct choice first, and explanation. The app shuffles the choices.
3. Levels 1 to 5 correspond to Classes 1–2, 3–5, 6–8, 9–10 and 11–12. Include at least three current questions for each band across the rolling two weeks. Aim for five or more. No publication is required on days without enough reliable news.
4. Use Python 3.11 or newer with curl. Run `python3 -m unittest -v`, `python3 publish.py`, then `python3 publish.py --check`. To collect locally, run `python3 collect.py`. Keep review.json outside version control.
5. Review the changes and merge the approved file and latest.json together into main. On the same date increment revision. For a correction remove the affected card and use a new story key. Keep the date of the source. Never reuse an ID for a different answer. Do not publish personal data, learner histories or credentials.

The client accepts schema 1, at most 100 questions per level and a maximum file size of 750,000 bytes. The news window is 14 days from each report. Older saved material is for dated revision. Downloading this file requires no account or API key.
