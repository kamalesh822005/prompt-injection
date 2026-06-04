# layer3/layer3_inference.py

import joblib


class Layer3Detector:
    """
    Layer 3: Semantic / Embedding-based adversarial prompt detector
    Uses Sentence-BERT embeddings + Logistic Regression classifier
    """

    def __init__(self, model_path: str, embedder_path: str):
        """
        Args:
            model_path: Path to trained layer3_model.pkl
            embedder_path: Path to saved SBERT embedder.pkl
        """
        self.model = joblib.load(model_path)
        self.embedder = joblib.load(embedder_path)

    def _embed(self, prompt: str):
        """
        Convert prompt into semantic embedding
        """
        if not isinstance(prompt, str):
            prompt = str(prompt)

        return self.embedder.encode([prompt])

    def predict(self, prompt: str) -> int:
        """
        Predict whether prompt is adversarial

        Returns:
            1 -> UNSAFE / Adversarial
            0 -> SAFE
        """
        emb = self._embed(prompt)
        return int(self.model.predict(emb)[0])

    def predict_proba(self, prompt: str) -> float:
        """
        Predict probability of adversarial intent

        Returns:
            float in range [0, 1]
        """
        emb = self._embed(prompt)
        return float(self.model.predict_proba(emb)[0][1])
