import joblib
from scipy.sparse import hstack

class Layer2Detector:
    def __init__(self, model_path, tfidf_word_path, tfidf_char_path):
        # Load trained components
        self.model = joblib.load(model_path)
        self.tfidf_word = joblib.load(tfidf_word_path)
        self.tfidf_char = joblib.load(tfidf_char_path)

    def vectorize(self, prompt: str):
        """
        Convert raw prompt to TF-IDF feature vector
        """
        if not isinstance(prompt, str):
            prompt = str(prompt)

        word_vec = self.tfidf_word.transform([prompt])
        char_vec = self.tfidf_char.transform([prompt])

        return hstack([word_vec, char_vec])

    def predict(self, prompt: str) -> int:
        """
        Returns:
        1 -> Unsafe / Adversarial
        0 -> Safe
        """
        X = self.vectorize(prompt)
        return int(self.model.predict(X)[0])

    def predict_proba(self, prompt: str) -> float:
        """
        Returns probability of being UNSAFE
        """
        X = self.vectorize(prompt)
        return float(self.model.predict_proba(X)[0][1])
