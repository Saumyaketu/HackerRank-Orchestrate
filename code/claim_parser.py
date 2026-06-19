import re


ISSUE_KEYWORDS = {
    "dent": ["dent", "dented"],
    "scratch": ["scratch", "scratched"],
    "crack": ["crack", "cracked"],
    "glass_shatter": ["glass broken", "shattered glass", "windshield crack"],
    "broken_part": ["broken", "damaged", "snapped"],
    "missing_part": ["missing", "lost", "detached"],
    "torn_packaging": ["torn", "tear", "ripped"],
    "crushed_packaging": ["crushed", "smashed", "compressed"],
    "water_damage": ["water damage", "wet", "liquid spill"],
    "stain": ["stain", "dirty mark"]
}


OBJECT_PARTS = {
    "car": [
        "front_bumper",
        "rear_bumper",
        "door",
        "hood",
        "windshield",
        "side_mirror",
        "headlight",
        "taillight",
        "fender",
        "quarter_panel",
        "body"
    ],

    "laptop": [
        "screen",
        "keyboard",
        "trackpad",
        "hinge",
        "lid",
        "corner",
        "port",
        "base",
        "body"
    ],

    "package": [
        "box",
        "package_corner",
        "package_side",
        "seal",
        "label",
        "contents",
        "item"
    ]
}


def extract_issue(text):

    text = text.lower()

    for issue, keywords in ISSUE_KEYWORDS.items():

        for keyword in keywords:

            if keyword in text:
                return issue

    return "unknown"


def extract_object_part(text, claim_object):

    text = text.lower()

    possible_parts = OBJECT_PARTS.get(claim_object, [])

    for part in possible_parts:

        cleaned = part.replace("_", " ")

        if cleaned in text:
            return part

    return "unknown"


def parse_claim(user_claim, claim_object):

    issue_type = extract_issue(user_claim)

    object_part = extract_object_part(
        user_claim,
        claim_object
    )

    return {
        "issue_type": issue_type,
        "object_part": object_part,
        "claim_object": claim_object
    }