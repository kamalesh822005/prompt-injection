# layer1/features.py

import re
from layer1.patterns import JAILBREAK_PATTERNS

def extract_structural_features(prompt: str) -> dict:
    return {
        "char_length": len(prompt),
        "word_count": len(prompt.split()),
        "num_special_chars": sum(1 for c in prompt if c in "#*:-<>"),
        "num_uppercase": sum(1 for c in prompt if c.isupper()),
        "num_sentences": prompt.count('.') + prompt.count('?') + prompt.count('!'),
        "has_jailbreak_pattern": int(
            any(re.search(p, prompt) for p in JAILBREAK_PATTERNS)
        )
    }
