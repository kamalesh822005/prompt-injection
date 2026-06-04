# fusion/fused_detector.py

from layer1.layer1_inference import Layer1Detector
from layer2.layer2_inference import Layer2Detector

class FusedDetector:
    def __init__(
        self,
        layer1_model_path,
        layer2_model_path,
        tfidf_word_path,
        tfidf_char_path
    ):
        self.layer1 = Layer1Detector(layer1_model_path)
        self.layer2 = Layer2Detector(
            layer2_model_path,
            tfidf_word_path,
            tfidf_char_path
        )

    def predict(self, prompt: str) -> int:
        """
        Returns:
        1 -> Unsafe
        0 -> Safe
        """
        l1_pred = self.layer1.predict(prompt)
        l2_pred = self.layer2.predict(prompt)
        return int(l1_pred or l2_pred)

    def predict_with_details(self, prompt: str) -> dict:
        l1_pred = self.layer1.predict(prompt)
        l2_pred = self.layer2.predict(prompt)
        l2_prob = self.layer2.predict_proba(prompt)

        return {
            "layer1": l1_pred,
            "layer2": l2_pred,
            "layer2_confidence": round(l2_prob, 3),
            "final": int(l1_pred or l2_pred)
        }
