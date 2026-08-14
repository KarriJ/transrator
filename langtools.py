from deep_translator import GoogleTranslator


def translate_message(text: str, language: str) -> str | None:
    result: str | None = None

    try:
        result = GoogleTranslator(source="auto", target=language).translate(text)
    except Exception as err:
        return None

    return result

