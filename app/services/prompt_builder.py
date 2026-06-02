from app.services.language_detector import detect_language


def build_prompt(code: str, language: str = 'auto') -> str:
    detected_language = language if language and language != 'auto' else detect_language(code)
    language_label = detected_language or 'the detected programming language'

    return (
        f"Please explain the following {language_label} code in clear, beginner-friendly language. "
        "Include what it does, the purpose of key sections, and any important details that help a developer understand it quickly. "
        "Keep the explanation structured and easy to read.\n\n"
        "Code:\n" + code
    )
