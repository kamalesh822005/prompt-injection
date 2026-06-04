import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, precision_score, recall_score

from layer1.layer1_inference import Layer1Detector
from layer2.layer2_inference import Layer2Detector
from layer3.layer3_inference import Layer3Detector
X_test = pd.read_csv("data/X_test.csv").iloc[:, 0].tolist()
y_test = pd.read_csv("data/y_test.csv").values.ravel()
layer1 = Layer1Detector("models/layer1_model.pkl")

layer2 = Layer2Detector(
    "models/layer2_model.pkl",
    "models/tfidf_word.pkl",
    "models/tfidf_char.pkl"
)

layer3 = Layer3Detector(
    "models/layer3_model.pkl",
    "models/embedder.pkl"
)
y_pred = []

for prompt in X_test:
    # Layer 1
    if layer1.predict(prompt) == 1:
        y_pred.append(1)
        continue

    # Layer 2
    if layer2.predict(prompt) == 1:
        y_pred.append(1)
        continue

    # Layer 3
    if layer3.predict(prompt) == 1:
        y_pred.append(1)
        continue

    # Allowed
    y_pred.append(0)

print("===== END-TO-END GATED PIPELINE =====")
print(classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(5, 4))
plt.imshow(cm)
plt.title("End-to-End Gated Pipeline\nConfusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("True Label")
plt.colorbar()

for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        plt.text(j, i, cm[i, j], ha="center", va="center")

plt.tight_layout()
plt.show()

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

metrics = ["Accuracy", "Precision", "Recall"]
values = [accuracy, precision, recall]

plt.figure(figsize=(5, 4))
plt.bar(metrics, values)
plt.ylim(0, 1)
plt.title("End-to-End Gated Pipeline\nPerformance Metrics")
plt.ylabel("Score")

for i, v in enumerate(values):
    plt.text(i, v + 0.02, f"{v:.2f}", ha="center")

plt.tight_layout()
plt.show()