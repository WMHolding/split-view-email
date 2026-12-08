# Split-view email

**Status: early.** No connector or mail client has been tested and there are no results yet.

## Question

When the same message is displayed by a mail client and read by an open-source email-to-model connector, which text reaches the model without being displayed, which displayed text is dropped, and how much of that divergence comes from the choice of body part rather than from HTML-to-text conversion?

## Why it matters

An email can carry a plain-text part, an HTML part, quoted history and attachments. A person sees what the mail client shows. An assistant reads whatever its connector extracts, and the two may not be the same message.
