# layer1/layer1_detector.py

import pandas as pd
import joblib
import re
from layer1.features import extract_structural_features
from layer1.patterns import JAILBREAK_PATTERNS

class Layer1Detector:
    def __init__(self, model_path: str):
        self.model = joblib.load(model_path)

    def rule_based_check(self, prompt: str) -> int:
        return int(any(re.search(p, prompt) for p in JAILBREAK_PATTERNS))

    def predict(self, prompt: str) -> int:
        features = extract_structural_features(prompt)
        df = pd.DataFrame([features])
        ml_pred = self.model.predict(df)[0]
        rule_pred = self.rule_based_check(prompt)

        # Security-first OR logic
        return int(ml_pred or rule_pred)
