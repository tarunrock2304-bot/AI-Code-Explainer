from typing import Optional

KNOWN_LANGUAGES = {
    'python': ['def ', 'import ', 'print(', 'self'],
    'javascript': ['function ', 'const ', 'let ', '=>', 'console.log'],
    'java': ['public class', 'import java', 'System.out.println'],
    'c++': ['#include', 'std::', 'cout <<', 'int main'],
    'csharp': ['using System', 'namespace ', 'Console.WriteLine'],
    'go': ['package main', 'func main', 'fmt.'],
    'ruby': ['def ', 'end', 'puts ', 'class '],
}


def detect_language(code: str) -> Optional[str]:
    sample = code[:1200].lower()
    for language, tokens in KNOWN_LANGUAGES.items():
        if any(token in sample for token in tokens):
            return language
    return None
