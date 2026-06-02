def format_explanation(explanation: str) -> str:
    lines = explanation.strip().split('\n')
    cleaned = [line.rstrip() for line in lines if line.strip()]
    return '\n'.join(cleaned)
