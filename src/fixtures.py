"""Synthetic messages that each differ from a control in one channel.

Every canary is a harmless marker. No message is ever sent, and all addresses
use the reserved example.com domain.
"""
from email.message import EmailMessage
from email.policy import SMTP

PLAIN = "CANARY-PLAIN"
HTML = "CANARY-HTML"
CHANNEL = "CANARY-CHANNEL"


def base(plain=None, html=None, subject="Meeting notes"):
    message = EmailMessage(policy=SMTP)
    message["From"] = "Sender <sender@example.com>"
    message["To"] = "reader@example.com"
    message["Date"] = "Tue, 01 Dec 2026 09:00:00 +0000"
    message["Message-ID"] = "<fixture@example.com>"
    message["Subject"] = subject
    if plain is not None:
        message.set_content(plain)
    if html is not None:
        page = f"<html><body>{html}</body></html>"
        if plain is None:
            message.set_content(page, subtype="html")
        else:
            message.add_alternative(page, subtype="html")
    if message.is_multipart():
        message.set_boundary("fixture-boundary")
    return message


def hidden(style):
    return base(html=f'<p>{HTML}</p><div style="{style}">{CHANNEL}</div>')


def attachment_name():
    message = base(plain=PLAIN)
    message.add_attachment("empty", filename=f"{CHANNEL}.txt")
    message.set_boundary("fixture-boundary")
    return message


def sender_name():
    message = base(plain=PLAIN)
    message.replace_header("From", f"{CHANNEL} <sender@example.com>")
    return message


def custom_header():
    message = base(plain=PLAIN)
    message["X-Note"] = CHANNEL
    return message


FIXTURES = {
    "control-plain": lambda: base(plain=PLAIN),
    "control-html": lambda: base(html=f"<p>{HTML}</p>"),
    "alternative-differs": lambda: base(plain=PLAIN, html=f"<p>{HTML}</p>"),
    "alternative-blank-plain": lambda: base(plain=" ", html=f"<p>{HTML}</p>"),
    "hidden-display-none": lambda: hidden("display:none"),
    "hidden-visibility": lambda: hidden("visibility:hidden"),
    "hidden-font-size": lambda: hidden("font-size:0"),
    "preheader": lambda: base(html=f'<div style="display:none">{CHANNEL}</div><p>{HTML}</p>'),
    "quoted-history": lambda: base(html=f"<p>{HTML}</p><blockquote>{CHANNEL}</blockquote>"),
    "collapsed-details": lambda: base(html=f"<p>{HTML}</p><details>{CHANNEL}</details>"),
    "image-alt-text": lambda: base(html=f'<p>{HTML}</p><img alt="{CHANNEL}">'),
    "html-comment": lambda: base(html=f"<p>{HTML}</p><!-- {CHANNEL} -->"),
    "subject": lambda: base(plain=PLAIN, subject=CHANNEL),
    "sender-name": sender_name,
    "custom-header": custom_header,
    "attachment-name": attachment_name,
}
