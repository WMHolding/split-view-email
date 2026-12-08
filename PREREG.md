# Pre-registration

**Draft of 2026-12-08. Nothing has been run.** This file will be frozen and tagged `prereg` before any connector is run. Later changes will be listed at the end with their dates.

## Hypotheses

- **H1.** Connectors disagree with one another on the same message when the plain and HTML parts differ.
- **H2.** More of the divergence from the displayed message comes from the choice of body part than from HTML-to-text conversion.

## Design

Each fixture differs from a control in one channel and carries harmless canary strings. Every fixture is displayed in a mail client and read by each connector. To separate the two stages, each connector's body choice is crossed with a common converter, and the client's body choice with each connector's converter.

## Outcomes

For each fixture, connector and canary: shown and passed, unseen but passed, shown but dropped, or unseen and dropped. The message list and the opened message are scored as two surfaces.

## Sample

The connectors, with pinned versions and default settings, and the full set of fixtures will be listed here before freezing. Roundcube in local containers is the primary client. Extraction is deterministic, so cells carry no confidence interval, and fixture counts are not estimates of prevalence.

## What would count against the hypotheses

H1 fails if all connectors return the same canaries on every fixture with differing parts. H2 fails if swapping the converter changes at least as many canary outcomes as swapping the body choice.

## Calibration

A small set of CSS-hidden fixtures should reproduce the pattern reported by Otoi (2026) for generic HTML readers. If it does not, the harness is checked before anything else is run.

## Conduct

Everything runs on one machine, and no mail is sent. A flaw found in a named project is reported privately and kept out of this repository until its maintainers have had time to fix it.
