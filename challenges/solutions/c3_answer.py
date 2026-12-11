def clean_answer(text, max_chars: int = 500) -> str:
    if text is None:
        return "(no answer)"
    text = text.strip()
    if len(text) > max_chars:
        return text[: max_chars - 1] + "…"
    return text
