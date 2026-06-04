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

