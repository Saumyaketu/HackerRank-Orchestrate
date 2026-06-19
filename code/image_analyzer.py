import cv2
import os
import numpy as np


def get_image_id(path):
    return os.path.splitext(os.path.basename(path))[0]


def check_blur(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    variance = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    return variance < 100


def check_brightness(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    brightness = np.mean(gray)

    return brightness < 40


def analyze_single_image(path):

    full_path = os.path.join(
        "..",
        "dataset",
        path
    )

    image = cv2.imread(full_path)

    if image is None:
        return {
            "valid": False,
            "risk_flags": ["non_original_image"]
        }

    risk_flags = []

    if check_blur(image):
        risk_flags.append("blurry_image")

    if check_brightness(image):
        risk_flags.append("low_light_or_glare")

    return {
        "valid": True,
        "risk_flags": risk_flags
    }

def analyze_images(image_paths):

    paths = image_paths.split(";")

    overall_flags = []

    supporting_ids = []

    valid_image = True

    for path in paths:

        result = analyze_single_image(path)

        image_id = get_image_id(path)

        supporting_ids.append(image_id)

        overall_flags.extend(
            result["risk_flags"]
        )

        if not result["valid"]:
            valid_image = False

    severity = "unknown"

    if len(overall_flags) == 0:
        severity = "medium"

    return {
        "valid_image": valid_image,
        "risk_flags": list(set(overall_flags)),
        "supporting_image_ids": supporting_ids,
        "severity": severity
    }