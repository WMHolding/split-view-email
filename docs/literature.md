# Split-view email: literature review and scoping decision

Date of search: 2026-12-08. All adoption figures were read on that date.

## 1. Decision in brief

**Narrow.** Two recent works already answer parts of the original question. Otoi (November 2026) measures CSS-hidden text in real mail and how much of it generic HTML-to-text readers return. The e2a paper (EMNLP 2026 demonstrations) carries payloads over eight email surfaces and measures detectors. We found no prior work, as of 2026-12-08, that runs existing email-to-model connectors on controlled MIME messages and compares their output with what a mail client displays.

**Refined question.** When the same message is displayed by a mail client and read by a widely used open-source email-to-model connector, which text reaches the model without being displayed, which displayed text is dropped, and how much of that divergence comes from the choice of body part rather than from HTML-to-text conversion?

## 2. Closest prior work

"Read" states how much of each source we read. Numbers come from the source named.

### 2.1 Works that overlap directly

**Otoi, "Hidden to Whom? Invisible Text in Ordinary HTML Email and the Rules Against It".** Research Square preprint, 2 November 2026, not peer reviewed. <https://www.researchsquare.com/article/rs-11230329/v1>. Read: main text.

- *Tested:* 53,914 sampled messages from one personal Gmail mailbox (2005 to 2026), a second mailbox of the same owner, 7,422 archived newsletters, the SpamAssassin corpus and a Spam Archive sample. The visibility oracle is a static CSS analyser checked against headless Chromium (99.998% node agreement), with a pixel check on 699 nodes.
- *Measured:* prevalence of hidden text, and the share of hidden regions returned by several readers.
- *Findings:* 33.0% of HTML messages in 2026 contain a hidden region of 20 or more characters, and 86% of messages with such a region have only leading preheader text. BeautifulSoup `get_text` and lxml `text_content` return about 99% of hidden regions, html2text about 90%, Chromium `innerText` 28%, and a modelled reader that prefers the plain part about a third. The plain part diverges from the visible HTML in 17.4% of messages in mailbox 1, 3.6% in mailbox 2 and 22.3% in the Spam Archive sample.
- *Not covered:* any real connector, framework loader or MCP server; body selection as implemented; visible text that is dropped; attachments, file names, attached messages and collapsed quotes. Client behaviour comes from compatibility tables, not from running clients.

**Zhang et al., "e2a: A Secure Agent-Native Email Gateway with Phishing and Prompt-Injection Defense".** EMNLP 2026 System Demonstrations, pp. 199 to 207. <https://aclanthology.org/2026.emnlp-demos.19/>. Benchmark: <https://github.com/tokencanopy/e2a-bench>. Read: through limitations and conclusion.

- *Tested:* 2,794 injection messages and 2,039 benign messages as .eml. Payloads travel over eight surfaces: plain text, visible HTML, CSS-hidden HTML, mismatched alternatives, quoted thread, header, PDF attachment, and encoded text. A further 3,000 messages cover phishing.
- *Measured:* detector AUC under one simple plain-preferring parse and under the authors' structured view.
- *Findings:* the simple parse costs 0.15 to 0.31 AUC. In 6,907 real malicious messages, 4% carried CSS-hidden text and about 0% carried payloads in mismatched alternatives or PDF attachments.
- *Not covered:* existing connectors, display by a mail client as ground truth, and dropped visible text. The paper asserts, but does not measure, that common tooling takes the plain part. Its gateway is prior art for a structure-aware extractor.

**email-mcp-go, pull request 36 (merged; opened 5 November 2026).** <https://github.com/EmadMokhtar/email-mcp-go/pull/36>. Read: pull request description. The repository has 1 star.

- One MCP server replaced a plain-preferring rule with a written model of what a mail client shows: last displayable alternative, root of `multipart/related`, all text parts elsewhere. It also reports `alternatives_differ` and `text_left_out`.
- It tests its own code only, and does not compare connectors or run a mail client according to the description. It is direct prior art for the planned reference extractor.

### 2.2 The same question in other formats

**Liu and Ming, "What Users See Is Not What Models Read: Split-View PDFs in Document-to-LLM Supply Chains".** arXiv 2606.15020v3, IEEE S&P 2027. <https://arxiv.org/abs/2606.15020>. Read: in full.

- *Tested:* 25 extraction gaps, 16 PDF stacks and 7 commercial services, using single-mechanism canary files and 1,260 matched-control runs.
- *Findings:* each service exposes 12 to 21 of 25 gaps; controls gave 0 hits; the ingestion stack, not the model name, drives exposure. PDF only.

**Li, "When File Ingestion Misleads Language Models: Measuring and Mitigating Divergences in Office Documents".** arXiv 2611.05806v1, 4 November 2026. <https://arxiv.org/abs/2611.05806>. Read: in full.

- *Tested:* 10 extractors on Office files, 2,229 real files for prevalence, and 8 assistants or agents.
- *Findings:* 31 divergent channels (19 injection, 12 omission); 64% of 400 attack trials succeed; the Prism defence flags 2.6% of 193 benign files. It names email among the formats left for future work, which supports the gap and signals likely competition.

**Rashidi, "Labelled-Metadata Channels and Declarative Payload Phrasing in Hidden Prompt Injection: A Cross-Format Measurement Study".** Research Square, 11 August 2026. <https://www.researchsquare.com/article/rs-10646218/v1>. Read: about 7 of 21 pages. It uses 60 canary carriers, 21 extraction pipelines and 2,902 trials over eleven format families. Email is a delivery route, not a tested format, in the pages read.

**Castagnaro et al., "The Hidden Threat in Plain Text: Attacking RAG Data Loaders".** arXiv 2507.05093. <https://arxiv.org/abs/2507.05093>. Read: web version, in part. It applies 19 techniques to 5 loaders on PDF, HTML and DOCX, with 74.4% success. No .eml tests were found.

**Thienpreecha and Subramanian, "CrackedPDFs".** arXiv 2607.19396v2. <https://arxiv.org/abs/2607.19396>. Read: in full. It offers 29,322 generated PDFs with paired benign confounders. The hybrid detector reaches F1 0.960, against 0.390 for PromptGuard on extracted text. PDF only.

### 2.3 Email agent security without extraction measurement

**Wu et al., "Your Mailbox Is Mine".** arXiv 2507.02699v3, accepted at NDSS 2027. <https://arxiv.org/abs/2507.02699>. Read: in full. Forged mailbox protocol state in the body text hijacks agents in 353 of 480 cases (73.54%) over 4 frameworks and 6 models, and all 63 real applications tested. MIME structure and rendering are not varied.

**Hashmi, Patel and Yin, "Prompt Injection Detection for Email Agents Through Attack Chain Modeling".** arXiv 2609.30657v1. <https://arxiv.org/abs/2609.30657>. Read: in full. A text-level detector reaches a strict mean F1 of 0.406, against 0.216 for the best pretrained detector. Email is treated as text.

**Forcepoint X-Labs.** <https://www.forcepoint.com/blog/x-labs/html-payload-hijacks-email-summarizer>. Read: page. One message and one custom Outlook add-in: 537 characters displayed, 1,009 sent to the model, 10 of 10 injected runs succeed. No parser comparison.

**LivePI**, arXiv 2605.17986, <https://arxiv.org/abs/2605.17986>, read in part: 50 email cases, 2% to 20% success by model, no MIME variants found. **"Who Speaks for Whom"**, Zenodo, 16 November 2026, <https://zenodo.org/records/24271286>, record page only: 12 instructions in replies to one drafting agent; the page does not mention MIME parts or connectors.

### 2.4 MIME ambiguity and concealment aimed at filters

- **Andarzian, Meyers and Poll, "Email Smuggling with Differential Fuzzing of MIME Parsers"**, LangSec workshop 2025. <https://langsechq.gitlab.io/spw25/papers/andarzian-email-smuggling-differentials.pdf>. Read: introduction, targets and conclusion. Fuzzing Postfix, SpamAssassin, ClamAV and Evolution gave 448 test cases and 15 root causes, 3 of them exploitable against filters. Thunderbird was also checked. No model pipeline.
- **Zhang et al., "Inbox Invasion: Exploiting MIME Ambiguities to Evade Email Attachment Detectors"**, CCS 2024. <https://doi.org/10.1145/3658644.3670386>. Bibliographic record verified; paper not read. A secondary summary reports 16 detectors, 7 clients and 19 new evasion methods.
- **Guo et al., "Email Cloaking"**, ESORICS 2025. <https://doi.org/10.1007/978-3-032-07901-5_8>. Bibliographic record verified; paper not read. Otoi reports 102,156 cloaked messages among 3,638,303.
- **Betts et al., "Exploring Content Concealment in Email"**, eCrime 2024. <https://arxiv.org/abs/2410.11169>. Abstract read.
- **"Measuring Modern Phishing Tactics"**. <https://arxiv.org/abs/2506.20228>. Abstract read. In 386 phishing messages, 47.0% used text in images. This motivates an omission channel.
- **Cisco Talos on hidden text salting.** <https://blog.talosintelligence.com/too-salty-to-handle-exposing-cases-of-css-abuse-for-hidden-text-salting/>. Read: page. Salt appears in preheader, header, body and attachments.

## 3. The gap that remains

| Aspect | Otoi | e2a | Office and PDF studies | This study |
|---|---|---|---|---|
| Email MIME structure varied one factor at a time | No | Partly (eight surfaces) | No | Yes |
| Existing connectors and loaders executed | No (generic readers) | No (one simple parse) | Yes, other formats | Yes |
| Display by a real mail client as ground truth | No (Chromium, tables) | No | Other formats | Yes |
| Displayed text that is dropped | No | No | Office study only | Yes |
| Body selection separated from conversion | No | No | Not applicable | Yes |

We do not claim novelty for hidden CSS text passing through HTML-to-text converters, for prevalence, for payloads over several email surfaces, or for a structure-aware extractor.

## 4. Why narrow rather than keep or replace

- **Not keep.** The slice "hidden CSS by generic converter" would duplicate Otoi. A general claim about several email surfaces would overlap e2a.
- **Not replace.** The connector comparison is unmeasured, and can run on this machine without a model, a network service or an API key.
- **The policies really differ.** Our reading of source code shows plain-only, plain-preferring, HTML-preferring and raw-source behaviour among current tools. A uniform result is therefore unlikely, although code reading is not a measurement.
- **Each outcome is informative.** If connectors mostly use the plain part, removing hidden HTML does not protect them when a plain part exists. If they mostly use HTML, conversion dominates and Otoi's reader rates apply to agents. If they agree with clients, a common assumption in the literature is wrong.

**Design consequences**

1. Keep hidden CSS as a small calibration set that should reproduce Otoi's reader pattern.
2. Concentrate on: alternative order and nesting; stub, blank or missing plain part; several text parts; inline and named text parts; `message/rfc822`; calendar parts; attachment names; display names and other headers; quoted history; preheader; and text in images.
3. Score two outcomes per fixture: unseen but passed, and seen but dropped.
4. Separate the stages by crossing them: each connector's own body choice with a common converter, and the client's body choice with each connector's converter.
5. Treat the message list and the opened message as two surfaces, because preheader text is displayed in one and hidden in the other.
6. Present the reference extractor as a check on the measurements, compared with the e2a gateway and the email-mcp-go rule, not as a new idea.

## 5. Candidate parsers and connectors

The working list and our notes on how each named tool selects a body are not published. They were made by reading code, and any flaw they suggest will go to the maintainers before it appears here.

## 6. Reference renderers

Roundcube with Dovecot in local containers is the planned primary client, because it can be scripted and pinned to a version without sending mail. Claims will name the client used.

## 7. Threats to validity

1. **Simulated provider data.** Gmail connectors receive JSON that Gmail has already parsed. A local converter may differ from the real service, especially on malformed or nested messages. Results for those tools should be reported separately and limited to well-formed messages.
2. **Client coverage.** Roundcube, Apple Mail and Outlook for Mac do not represent Gmail or Outlook on the web. Claims must name the client.
3. **Meaning of "displayed".** Preheaders, collapsed quotes and attachment names depend on the surface and on user action. Low contrast and tiny text need a stated threshold.
4. **Sampling of tools.** Stars and downloads are not deployments, and the list favours open-source projects.
5. **Version drift and defaults.** Several projects changed body handling in recent weeks. Versions must be pinned, and default settings reported apart from options.
6. **Synthetic messages.** The fixtures show what can happen, not how often. Otoi gives prevalence for one owner's mail, and e2a reports almost no mismatched-alternative payloads in real malicious mail.
7. **Reaching the model is not influence.** A canary in the extracted text does not show that a model would act on it.
8. **Counting.** The number of divergent channels depends on how channels are split. Report per-channel results, not only totals.
9. **Concurrent work.** The Office study names email as future work, and e2a-bench could be pointed at connectors with modest effort.

## 8. Search log

All searches were run on 2026-12-08. "Opened" lists what was read beyond the result list.

### 8.1 Web search

| Query | Opened |
|---|---|
| arXiv 2026 email MIME multipart/alternative LLM agent text extraction differs from rendered email hidden HTML measurement parsers | Nothing closer |
| "multipart/alternative" prompt injection LLM email assistant plain text part differs from HTML part research | Postfleet security page |
| what users see is not what email agents read human-visible vs model-visible email render extract divergence paper 2026 | Forcepoint |
| email agent "hidden text" HTML email connector MCP Gmail server text/plain body extraction security study "display:none" comparison of open-source email parsers LLM | Nothing closer |
| Inbox Invasion exploiting MIME ambiguities to evade email attachment detectors CCS 2024 | Results only |
| email rendering inconsistencies email clients HTML CSS measurement security paper (Kobold letters) | Results only |
| Cisco Talos "hidden text salting" email CSS abuse LLM 2025 2026 prevalence | Talos article |
| Gemini Gmail summary hidden HTML prompt injection 0din "Phishing for Gemini"; Copilot Outlook summary hidden text 2026 | Results only |
| email agents benchmark hidden channels "preheader" OR "quoted history" OR "attachment filename" prompt injection arXiv 2026 | arXiv 2610.10620, 2610.31404, 2605.17986; Zenodo 24567399 |
| "text/plain" part hidden prompt injection email AI agent reads plain text human sees HTML split "multipart" blog research 2026 | One open project issue, not named here |
| Sublime Security prompt injection email campaign October 2026 hidden HTML Unicode tag characters | Results only |
| HTML-to-text converters LLM pipelines hidden text CSS visibility benchmark 2026 | Results only |
| spam multipart/alternative text part HTML part mismatch detection SpamAssassin MPART_ALT_DIFF | Results only |
| email "split view" OR "dual view" OR "two views" AI agent versus human (arXiv, OpenReview, ACL, USENIX, ACM, NDSS, ePrint, Zenodo, SSRN, IEEE) | arXiv 2604.27202, 2610.24999 |
| hidden HTML content email LLM summarizer invisible to user parser comparison (arXiv, OpenReview, Hugging Face, Zenodo) | arXiv 2508.17884 |
| RAG data loaders hidden text attack "The Hidden Threat in Plain Text" UnstructuredEmailLoader | arXiv 2507.05093 |
| Exact titles: "Hidden to Whom"; "Email Smuggling with Differential Fuzzing"; "Exploring Content Concealment in Email"; "Email cloaking" | Otoi and smuggling PDFs |
| measurement study MCP email servers Gmail connectors which MIME part body selection open-source comparison 2026 | Nothing closer |
| email parser differential AI agent sees different message than human "MIME" "LLM" 2026 | Nothing closer |
| unstructured partition_email multipart alternative; LangChain GmailLoader text/plain only (github.com) | Results only |
| measurement study email MCP servers connectors which MIME part returned to LLM versus mail client display divergence 2026 (extended mode) | email-mcp-go PR 36, Postfleet blog |
| email .eml parser LLM agent hidden content "multipart/alternative" benchmark dataset rendered view mismatch (OpenReview, Hugging Face, Semantic Scholar) | Nothing closer |

### 8.2 Scholarly indexes and code search

| Query | Where | Result |
|---|---|---|
| email+MIME+LLM; email+"prompt injection"+HTML; email+"hidden text"; "email agents"+injection; email+parser+divergence; MIME+ambiguity; email+rendering+"language model"; "extraction divergence" | arXiv API | Answered; opened arXiv 2609.30683; nothing closer than the named papers |
| "split-view"; email+"parsing differential"; render+extract+"prompt injection"; "human-visible"+LLM; email+"model context protocol"; invisible+email+LLM; HTML+"text extraction"+hidden; "email assistants"+security; multipart+email | arXiv API (all but the last were retries) | Answered; titles screened; abstract of 2506.20228 read |
| "hidden prompt"+email; "perception gap"+LLM+document | arXiv API | Failed: one failed twice, the other failed once and was not retried |
| email MIME parsing inconsistency large language model agent; hidden text HTML email prompt injection extraction; multipart alternative email plain text HTML discrepancy; email rendering versus text extraction LLM; invisible content email AI assistant summarisation; MIME ambiguities email; email agent connector text extraction security; hidden text salting email detection; human visible versus machine readable content documents LLM ingestion; quoted reply email LLM prompt injection | OpenAlex, from 2024 | All answered; surfaced and opened Otoi, e2a and Rashidi |
| The same ten queries | Semantic Scholar API | One answered with nothing relevant; nine were refused (HTTP 429) |
| gmail mcp server; email mcp server; imap mcp; outlook mcp; eml prompt injection; email prompt injection sanitizer; email hidden text llm; email parser llm | GitHub repository search | Connector candidates; the last four gave nothing relevant |
| Body-selection code in the tools of section 5.1 and RAGFlow | GitHub contents and code search | Read in part; search rate limit reached at the end, so Inbox Zero was not inspected |

**Limits of the search.** Semantic Scholar was mostly unavailable. OpenReview and Hugging Face were reached only through web search. Paywalled papers were not read. Unindexed or very recent work may have been missed, so the search should be repeated before submission.
