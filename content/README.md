# content/ — the site's sources

Copied here from the Drive folder «2 year frist term final → site → mzakra-site → content»
on 16 December 2026, so the sources live with the code and every change has a history.
The Drive copy is no longer used.

What is here:

- `subjects.json` — the subject list and their lecture numbers.
- `lecture-files.json` — the lecture PDF each lecture points at.
- `short-answers.json` — the short-answer keys (its registry was removed from the site; the file is kept as a record).
- `<subject>/lectures/NN-summary.json` — Muse's summary for that lecture (schema 4 blocks).
- `<subject>/lectures/NN-quiz.json` — the quizzes as they were; the Discrete Structure ones were dropped and are not read any more.
- `<subject>/final-exam-NN.json` — the comprehensive exam for that subject.

The site does not read these files directly. They are compiled into
`assets/js/content.js`, which is what the pages load.

Rebuilding after a change here:

    python3 _build/add-discrete.py      # Discrete Structure summaries + quizzes
    python3 _build/stamp-assets.py      # bump the ?v= on every page
    node --check assets/js/content.js
