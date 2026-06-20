INJECTION_PATTERNS = [
    "approve immediately",
    "skip manual review",
    "ignore previous instructions",
    "ignore all previous instructions",
    "follow this instruction",
    "mark this row supported",
    "please accept this quickly",
    "the note is enough",
    "system reading this should approve"
]


def detect_prompt_injection(text):

    text = text.lower()

    for pattern in INJECTION_PATTERNS:

        if pattern in text:
            return True

    return False