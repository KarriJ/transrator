import requests
from io import BytesIO

from PIL import Image
import pytesseract


def image_to_text(image_url: str) -> str | None:
    try:
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()

        image = Image.open(BytesIO(response.content))

        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as err:
        print(err)

        if "Invalid URL" in str(err):
            return "Invalid URL" 

        return None