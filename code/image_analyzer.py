import cv2
import os
import numpy as np


def get_image_id(path):
    return os.path.splitext(os.path.basename(path))[0]


def check_blur(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    variance = cv2.Laplacian(gray, cv2.CV_64F).var()
    return variance < 100


def check_brightness(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)
    return brightness < 40


def compute_edge_density(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(
        gray,
        100,
        200
    )

    edge_pixels = np.sum(edges > 0)

    total_pixels = edges.shape[0] * edges.shape[1]

    density = edge_pixels / total_pixels

    return density


def estimate_damage_visibility(image):

    density = compute_edge_density(image)

    # heuristic thresholds

    if density < 0.01:
        return False

    return True


def analyze_single_image(path):

    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    full_path = os.path.join(
        BASE_DIR,
        "dataset",
        path
    )

    image = cv2.imread(full_path)

    if image is None:
        return {
            "valid": False,
            "risk_flags": ["non_original_image"],
            "damage_visible": False
        }

    risk_flags = []

    if check_blur(image):
        risk_flags.append("blurry_image")

    if check_brightness(image):
        risk_flags.append("low_light_or_glare")

    damage_visible = estimate_damage_visibility(
        image
    )

    if not damage_visible:
        risk_flags.append("damage_not_visible")

    return {
        "valid": True,
        "risk_flags": risk_flags,
        "damage_visible": damage_visible
    }


def analyze_images(image_paths):

    paths = image_paths.split(";")

    overall_flags = []

    supporting_ids = []

    valid_image = True

    visible_damage_count = 0

    for path in paths:

        result = analyze_single_image(path)

        image_id = get_image_id(path)

        supporting_ids.append(image_id)

        overall_flags.extend(
            result["risk_flags"]
        )

        if not result["valid"]:
            valid_image = False

        if result["damage_visible"]:
            visible_damage_count += 1

    severity = "unknown"

    if visible_damage_count >= 2:
        severity = "high"

    elif visible_damage_count == 1:
        severity = "medium"

    elif visible_damage_count == 0:
        severity = "none"

    return {
        "valid_image": valid_image,
        "risk_flags": list(set(overall_flags)),
        "supporting_image_ids": supporting_ids,
        "severity": severity,
        "damage_visible": visible_damage_count > 0
    }