import requests
from config import AZURE_VISION_ENDPOINT, AZURE_VISION_KEY


def analyze_image(image_bytes=None, image_url=None):
    """
    Call Azure Vision API for image analysis.
    Supports image upload or image URL.
    """

    url = AZURE_VISION_ENDPOINT + "vision/v3.2/analyze"

    params = {
        "visualFeatures": "Tags,Description,Objects,Color,Categories",
        "details": "Landmarks",
        "language": "en"
    }

    headers = {
        "Ocp-Apim-Subscription-Key": AZURE_VISION_KEY
    }

    if image_url:
        data = {"url": image_url}
        response = requests.post(url, headers=headers, params=params, json=data)
    else:
        headers["Content-Type"] = "application/octet-stream"
        response = requests.post(url, headers=headers, params=params, data=image_bytes)

    response.raise_for_status()
    return response.json()
