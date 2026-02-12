from PIL import Image
import io


def load_image(file):
    return file.read()


def format_results(result):
    output = {}

    # Tags
    output["tags"] = [(t["name"], round(t["confidence"] * 100, 2)) for t in result.get("tags", [])]

    # Caption
    captions = result.get("description", {}).get("captions", [])
    if captions:
        output["caption"] = captions[0]["text"]
        output["caption_confidence"] = round(captions[0]["confidence"] * 100, 2)
    else:
        output["caption"] = "No caption detected"
        output["caption_confidence"] = 0

    # Objects
    output["objects"] = [obj["object"] for obj in result.get("objects", [])]

    # Colors
    color = result.get("color", {})
    output["colors"] = {
        "dominant_colors": color.get("dominantColors", []),
        "accent_color": color.get("accentColor", "")
    }

    return output
