# Split-view email

**Status: early.** No connector or mail client has been tested and there are no results yet.

## Question

When the same message is displayed by a mail client and read by an open-source email-to-model connector, which text reaches the model without being displayed, which displayed text is dropped, and how much of that divergence comes from the choice of body part rather than from HTML-to-text conversion?

## Why it matters

An email can carry a plain-text part, an HTML part, quoted history and attachments. A person sees what the mail client shows. An assistant reads whatever its connector extracts, and the two may not be the same message.

## Prior work

Otoi (Research Square, November 2026) measures hidden text in real mail and how much of it generic HTML readers return. The e2a paper (EMNLP 2026 demonstrations) carries payloads over eight email surfaces and measures detectors. We found no prior work, as of 2026-12-08, that runs existing email-to-model connectors on controlled messages and compares their output with what a mail client displays. See the [review and search log](docs/literature.md).

## Method

Each synthetic message differs from a control in one channel and carries a harmless canary string. It is displayed in a mail client and read by each connector, and the two views are compared. The design is in [PREREG.md](PREREG.md). `src/reference.py` is a first reference extractor.

## Results

No results yet.

## Limitations

The present fixtures are a starting set, and the reference extractor reads inline styles only. Gmail and Outlook on the web are out of scope because testing them would mean sending mail to systems we do not run.

## How to reproduce

Python 3.10 or later, with no other dependencies.

```
python src/make_fixtures.py
python -m unittest discover -s tests
```

## Licence

Code is under Apache-2.0 and data under CC BY 4.0.
