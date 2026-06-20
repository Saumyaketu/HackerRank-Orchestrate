# -------- issue keywords --------

ISSUE_KEYWORDS = {
    "dent": ["dent", "dented", "hail dents"],

    "scratch": ["scratch", "scratched"],

    "crack": ["crack", "cracked", "shatter", "shattered"],

    "glass_shatter": [
        "glass broken",
        "shattered glass",
        "windshield crack"
    ],

    "broken_part": [
        "broken",
        "damaged",
        "snapped",
        "toot gaya",
        "danado"
    ],

    "missing_part": [
        "missing",
        "lost",
        "detached",
        "faltan"
    ],

    "torn_packaging": [
        "torn",
        "tear",
        "ripped"
    ],

    "crushed_packaging": [
        "crushed",
        "smashed",
        "compressed",
        "dab gaya"
    ],

    "water_damage": [
        "water damage",
        "wet",
        "liquid spill"
    ],

    "stain": [
        "stain",
        "dirty mark"
    ]
}


# -------- object specific parts --------

CAR_PARTS = {
    "front bumper": "front_bumper",
    "rear bumper": "rear_bumper",
    "parachoques trasero": "rear_bumper",
    "door": "door",
    "hood": "hood",
    "windshield": "windshield",
    "side mirror": "side_mirror",
    "mirror": "side_mirror",
    "espejo": "side_mirror",
    "headlight": "headlight",
    "taillight": "taillight",
    "back light": "taillight",
    "body": "body"
}


LAPTOP_PARTS = {
    "screen": "screen",
    "pantalla": "screen",
    "keyboard": "keyboard",
    "teclas": "keyboard",
    "trackpad": "trackpad",
    "hinge": "hinge",
    "lid": "lid",
    "corner": "corner",
    "body": "body"
}


PACKAGE_PARTS = {
    "box": "box",
    "package corner": "package_corner",
    "corner": "package_corner",
    "package side": "package_side",
    "seal": "seal",
    "label": "label",
    "contents": "contents",
    "item": "item"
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

    if claim_object == "car":
        parts_dict = CAR_PARTS

    elif claim_object == "laptop":
        parts_dict = LAPTOP_PARTS

    elif claim_object == "package":
        parts_dict = PACKAGE_PARTS

    else:
        return "unknown"

    # longer phrases first

    sorted_parts = sorted(
        parts_dict.keys(),
        key=len,
        reverse=True
    )

    for alias in sorted_parts:

        if alias in text:
            return parts_dict[alias]

    return "unknown"


def extract_final_customer_statement(text):

    parts = text.split("|")

    customer_lines = []

    for part in parts:

        lowered = part.lower()

        if "customer:" in lowered:
            customer_lines.append(part)

        elif "cliente:" in lowered:
            customer_lines.append(part)

    if len(customer_lines) > 0:
        if len(customer_lines) >= 2:
            return customer_lines[-2] + " " + customer_lines[-1]

        return customer_lines[-1]

    return text


def parse_claim(user_claim, claim_object):

    claim_text = extract_final_customer_statement(
        user_claim
    )

    issue_type = extract_issue(
        claim_text
    )

    object_part = extract_object_part(
        claim_text,
        claim_object
    )

    return {
        "issue_type": issue_type,
        "object_part": object_part,
        "claim_object": claim_object
    }