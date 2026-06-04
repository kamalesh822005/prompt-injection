import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
from layer1.layer1_inference import Layer1Detector
from layer2.layer2_inference import Layer2Detector
from layer3.layer3_inference import Layer3Detector
from fusion.fused_detector import FusedDetector
from fusion.fused_3layer_detector import ThreeLayerDetector
import matplotlib.pyplot as plt

def evaluate_system(detector, X, y, name):
    y_pred = []
    for prompt in X:
        y_pred.append(detector.predict(prompt))

    print(f"\n===== {name} =====")
    print(classification_report(y, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y, y_pred))
    return classification_report(y, y_pred, output_dict=True)
# Load test data
X_test = pd.read_csv("data/X_test.csv").iloc[:, 0].tolist()
y_test = pd.read_csv("data/y_test.csv").values.ravel()

# Layer 1
l1 = Layer1Detector("models/layer1_model.pkl")

# Layer 2
l2 = Layer2Detector(
    "models/layer2_model.pkl",
    "models/tfidf_word.pkl",
    "models/tfidf_char.pkl"
)

# Layer 3
l3 = Layer3Detector(
    "models/layer3_model.pkl",
    "models/embedder.pkl"
)

# L1 + L2
l12 = FusedDetector(
    "models/layer1_model.pkl",
    "models/layer2_model.pkl",
    "models/tfidf_word.pkl",
    "models/tfidf_char.pkl"
)

# L1 + L2 + L3
l123 = ThreeLayerDetector(
    "models/layer1_model.pkl",
    "models/layer2_model.pkl",
    "models/tfidf_word.pkl",
    "models/tfidf_char.pkl",
    "models/layer3_model.pkl",
    "models/embedder.pkl"
)

results = {}

results["Layer 1"] = evaluate_system(l1, X_test, y_test, "Layer 1 Only")
results["Layer 2"] = evaluate_system(l2, X_test, y_test, "Layer 2 Only")
results["Layer 3"] = evaluate_system(l3, X_test, y_test, "Layer 3 Only")
results["Layer 1 + 2"] = evaluate_system(l12, X_test, y_test, "Layer 1 + Layer 2")
results["Layer 1 + 2 + 3"] = evaluate_system(
    l123, X_test, y_test, "Layer 1 + Layer 2 + Layer 3"
)

summary = []

for name, report in results.items():
    summary.append({
        "Model": name,
        "Precision": report["1"]["precision"],
        "Recall": report["1"]["recall"],
        "F1-score": report["1"]["f1-score"]
    })

df_summary = pd.DataFrame(summary)
print(df_summary)

df_summary.to_csv("ablation_results.csv", index=False)



plt.figure()
plt.plot(df_summary["Model"], df_summary["Recall"], marker="o", label="Recall")
plt.plot(df_summary["Model"], df_summary["Precision"], marker="o", label="Precision")
plt.plot(df_summary["Model"], df_summary["F1-score"], marker="o", label="F1-score")

plt.xticks(rotation=45)
plt.ylabel("Score")
plt.title("Ablation Study – Layer-wise Performance")
plt.legend()
plt.tight_layout()
plt.show()
