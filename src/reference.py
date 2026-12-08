"""A first reference extractor: text from the body part a client would open.

It takes the last alternative and drops text hidden by inline styles. It does
not read style sheets, so it is a starting point and not a renderer.
"""
import re
from email import message_from_bytes
from email.policy import default
from html.parser import HTMLParser

HIDDEN = re.compile(r"display:none|visibility:hidden|font-size:0(?![.\d]*[1-9])")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIPPED = {"script", "style", "head", "template"}


class Visible(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        values = dict(attrs)
        style = re.sub(r"\s", "", values.get("style") or "").lower()
        hide = tag in SKIPPED or "hidden" in values or bool(HIDDEN.search(style))
        # Contents of a closed <details> are hidden, apart from its summary.
        hide = hide or (tag == "details" and "open" not in values)
        self.stack.append((tag, hide))

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                return

    def handle_data(self, data):
        hiding = [tag for tag, hide in self.stack if hide]
        in_summary = any(tag == "summary" for tag, _ in self.stack)
        if not hiding or (in_summary and set(hiding) == {"details"}):
            self.text.append(data)


def extract(raw):
    """Return the body text a person would be expected to see on opening."""
    message = message_from_bytes(raw, policy=default)
    body = message.get_body(preferencelist=("html", "plain"))
    if body is None:
        return ""
    content = body.get_content()
    if body.get_content_type() == "text/html":
        parser = Visible()
        parser.feed(content)
        parser.close()
        content = " ".join(parser.text)
    return " ".join(content.split())
