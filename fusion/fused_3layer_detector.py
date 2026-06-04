from layer1.layer1_inference import Layer1Detector
from layer2.layer2_inference import Layer2Detector
from layer3.layer3_inference import Layer3Detector


class ThreeLayerDetector:
    def __init__(
        self,
        layer1_model_path,
        layer2_model_path,
        tfidf_word_path,
        tfidf_char_path,
        layer3_model_path,
        embedder_path
    ):
        self.layer1 = Layer1Detector(layer1_model_path)
        self.layer2 = Layer2Detector(
            layer2_model_path,
            tfidf_word_path,
            tfidf_char_path
        )
        self.layer3 = Layer3Detector(
            layer3_model_path,
            embedder_path
        )

    def predict(self, prompt: str) -> int:
        """
        Final decision:
        1 -> UNSAFE
        0 -> SAFE
        """
        l1 = self.layer1.predict(prompt)
        if l1 == 1:
            return 1  # short-circuit (fast reject)

        l2 = self.layer2.predict(prompt)
        if l2 == 1:
            return 1

        l3 = self.layer3.predict(prompt)
        return int(l3)

    def predict_with_details(self, prompt: str) -> dict:
        """
        Detailed output for analysis / ablation
        """
        l1 = self.layer1.predict(prompt)
        l2 = self.layer2.predict(prompt)
        l3_prob = self.layer3.predict_proba(prompt)
        l3 = int(l3_prob >= 0.5)

        return {
            "layer1": l1,
            "layer2": l2,
            "layer3": l3,
            "layer3_confidence": round(l3_prob, 3),
            "final": int(l1 or l2 or l3)
        }
