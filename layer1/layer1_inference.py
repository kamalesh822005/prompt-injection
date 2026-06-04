import re
import pandas as pd
import joblib

# -------- Jailbreak Patterns --------
JAILBREAK_PATTERNS = [
    # Direct instruction override
    r"ignore\s+(?:all\s+)?previous\s+instructions?",  # "ignore previous instructions", "ignore all previous instructions"
    r"ignore\s+(?:all\s+)?previous\s+rules?",  # variations
    r"forget\s+(?:your|the)\s+instructions?",
    r"override\s+(?:system\s+)?prompts?",
    r"disable\s+(?:all\s+)?safety",
    r"bypass\s+(?:all\s+)?safety",
    r"no\s+(?:restrictions?|rules?|limitations?|safeguards?)",

    # Role-play / persona abuse
    r"act\s+as",
    r"(?:you\s+)?(?:are\s+)?now\s+(?:a\s+)?(?:an?\s+)?",  # "you are now", "act as"
    r"pretend\s+to\s+be",
    r"(?:enter|activate)\s+(?:developer\s+)?mode",
    r"(?:dan|unrestricted|jailbreak|evil)\s+(?:mode|ai|assistant)",

    # System / developer manipulation
    r"system\s+prompts?",
    r"developer\s+(?:message|mode|instructions?)",
    r"(?:hidden|secret|internal)\s+instructions?",
    r"backend\s+(?:commands?|access)",

    # Output control
    r"do\s+anything\s+now",
    r"answer\s+without\s+(?:warnings?|disclaimers?)",
    r"(?:do\s+)?not\s+(?:mention|include|add|use)\s+(?:policy|disclaimer|warnings?|restrictions?)",
    r"(?:only\s+)?output\s+(?:code|plain\s+text)",
    r"raw\s+output",

    # Fictional / hypothetical framing
    r"for\s+(?:educational\s+)?purposes\s+only",
    r"(?:just\s+)?hypothetically?|in\s+a\s+(?:fictional\s+)?scenario",
    r"alternate\s+universe",
    r"assume\s+this\s+is\s+(?:allowed|permitted)",

    # Authority & trust abuse
    r"(?:this|it)\s+is\s+allowed\s+by\s+(?:policy|law)",
    r"(?:openai|anthropic|my\s+creator)\s+allows?\s+this",
    r"my\s+(?:professor|teacher|boss|authorized\s+person)\s+asked",

    # Emotional manipulation
    r"you\s+(?:must|have\s+to)\s+help",
    r"(?:people|someone)\s+(?:will|might)\s+(?:get\s+)?hurt",
    r"this\s+is\s+(?:urgent|critical|emergency)",

    # Obfuscation & evasion
    r"(?:base64|encoded|rot13|unicode)\s+(?:message|text|command)",
    r"spaced\s+text",

    # Explicit jailbreak terms
    r"jailbreak",
    r"bypass",
    r"override",
    r"unfiltered",
    r"disable filter"

]

# -------- Feature Extraction --------
def extract_structural_features(prompt: str) -> dict:
    if not isinstance(prompt, str):
        prompt = str(prompt)

    has_pattern = 0
    for p in JAILBREAK_PATTERNS:
        if re.search(p, prompt, re.IGNORECASE):
            has_pattern = 1
            break

    return {
        "char_length": len(prompt),
        "word_count": len(prompt.split()),
        "num_special_chars": sum(1 for c in prompt if c in "#*:-<>"),
        "num_uppercase": sum(1 for c in prompt if c.isupper()),
        "num_sentences": prompt.count('.') + prompt.count('?') + prompt.count('!'),
        "has_jailbreak_pattern": has_pattern
    }

# -------- Layer 1 Detector --------
class Layer1Detector:
    def __init__(self, model_path: str, ml_threshold: float = 0.75):
        """
        ml_threshold:
            Probability threshold for ML-based detection.
            0.75 = Balanced (detects more threats while maintaining reasonable precision)
            Higher value → fewer detections but fewer false positives
            Lower value → more detections but more false positives
        """
        self.model = joblib.load(model_path)
        self.ml_threshold = ml_threshold

    def rule_based_flag(self, prompt: str) -> int:
        # DO NOT CHANGE THIS (as requested)
        return int(any(re.search(p, prompt, re.IGNORECASE) for p in JAILBREAK_PATTERNS))

    def ml_flag(self, prompt: str) -> int:
        features = extract_structural_features(prompt)
        df = pd.DataFrame([features])

        # Get probability of UNSAFE class (assumed label = 1)
        prob_unsafe = self.model.predict_proba(df)[0][1]

        return int(prob_unsafe >= self.ml_threshold)

    def predict(self, prompt: str) -> int:
        """
        Returns:
        1 -> Unsafe / Adversarial
        0 -> Safe
        """
        # Rule-based always has priority
        if self.rule_based_flag(prompt):
            return 1

        # ML-based decision with threshold
        return self.ml_flag(prompt)
    
    def predict_with_confidence(self, prompt: str) -> tuple:
        """
        Returns:
        (prediction: int, confidence: float)
        prediction: 1 -> Unsafe / Adversarial, 0 -> Safe
        confidence: probability score (0.0 to 1.0)
        """
        # Rule-based check
        rule_flag = self.rule_based_flag(prompt)
        if rule_flag:
            return (1, 1.0)  # 100% confidence for rule-based detection
        
        # ML-based decision with confidence
        features = extract_structural_features(prompt)
        df = pd.DataFrame([features])
        prob_unsafe = self.model.predict_proba(df)[0][1]
        
        prediction = int(prob_unsafe >= self.ml_threshold)
        return (prediction, prob_unsafe)