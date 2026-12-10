"""Train and evaluate the AutoInvoice neural-network classifier.

Model: TF-IDF vectorizer + Multi-Layer Perceptron (backpropagation).
This is the Neural Network tutorial (Tutorial 1) applied to invoice automation.
"""
import json
import time
from pathlib import Path

import joblib
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "invoices.csv"
MODEL_DIR = ROOT / "model"
OUTPUT_DIR = ROOT / "output"
MODEL_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

RANDOM_STATE = 42
TEST_SIZE = 0.20


def main():
    df = pd.read_csv(DATA_PATH)
    X = df["text"].astype(str)
    y = df["category"].astype(str)
    classes = sorted(y.unique().tolist())

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=800, sublinear_tf=True)),
        ("mlp", MLPClassifier(
            hidden_layer_sizes=(64, 32),
            activation="relu",
            solver="adam",
            alpha=0.001,
            batch_size=32,
            max_iter=800,
            random_state=RANDOM_STATE,
        )),
    ])

    t0 = time.perf_counter()
    pipeline.fit(X_train, y_train)
    train_seconds = time.perf_counter() - t0

    y_pred = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    macro_f1 = f1_score(y_test, y_pred, average="macro")
    weighted_f1 = f1_score(y_test, y_pred, average="weighted")
    report_dict = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
    cm = confusion_matrix(y_test, y_pred, labels=classes)

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    cv_scores = cross_val_score(pipeline, X_train, y_train, cv=cv, scoring="accuracy")

    dummy = DummyClassifier(strategy="most_frequent")
    dummy.fit(X_train, y_train)
    baseline_accuracy = accuracy_score(y_test, dummy.predict(X_test))

    sample = X_test.iloc[:50]
    t1 = time.perf_counter()
    for _ in range(10):
        pipeline.predict(sample)
    inference_ms_per_invoice = (time.perf_counter() - t1) / (len(sample) * 10) * 1000

    metrics = {
        "dataset": {
            "total_invoices": int(len(df)),
            "train_size": int(len(X_train)),
            "test_size": int(len(X_test)),
            "categories": classes,
            "invoices_per_category": int(len(df) / len(classes)),
        },
        "model": {
            "algorithm": "Multi-Layer Perceptron (Neural Network)",
            "vectorizer": "TF-IDF (1-2 grams, max_features=800)",
            "hidden_layers": [64, 32],
            "activation": "relu",
            "optimizer": "adam",
            "max_iter": 800,
            "random_state": RANDOM_STATE,
        },
        "results": {
            "test_accuracy": round(float(accuracy), 4),
            "macro_f1": round(float(macro_f1), 4),
            "weighted_f1": round(float(weighted_f1), 4),
            "baseline_majority_accuracy": round(float(baseline_accuracy), 4),
            "cross_val_mean": round(float(cv_scores.mean()), 4),
            "cross_val_std": round(float(cv_scores.std()), 4),
            "training_seconds": round(float(train_seconds), 2),
            "inference_ms_per_invoice": round(float(inference_ms_per_invoice), 4),
            "confusion_matrix": cm.tolist(),
            "classification_report": report_dict,
        },
    }

    joblib.dump(pipeline, MODEL_DIR / "invoice_classifier.joblib")
    with (OUTPUT_DIR / "metrics.json").open("w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False)

    with (OUTPUT_DIR / "evaluation_report.txt").open("w", encoding="utf-8") as f:
        f.write("AutoInvoice - Neural Network classifier evaluation\n")
        f.write("=" * 55 + "\n\n")
        f.write(f"Dataset: {len(df)} invoices, {len(classes)} categories\n")
        f.write(f"Train / Test: {len(X_train)} / {len(X_test)}\n\n")
        f.write(f"Test accuracy      : {accuracy:.4f}\n")
        f.write(f"Macro F1           : {macro_f1:.4f}\n")
        f.write(f"Weighted F1        : {weighted_f1:.4f}\n")
        f.write(f"5-fold CV accuracy : {cv_scores.mean():.4f} +/- {cv_scores.std():.4f}\n")
        f.write(f"Majority baseline  : {baseline_accuracy:.4f}\n")
        f.write(f"Training time      : {train_seconds:.2f} s\n")
        f.write(f"Inference time     : {inference_ms_per_invoice:.4f} ms / invoice\n\n")
        f.write("Classification report:\n")
        f.write(classification_report(y_test, y_pred, zero_division=0))
        f.write("\nConfusion matrix (rows=true, cols=predicted), labels order:\n")
        f.write("  " + "  ".join(c[:8] for c in classes) + "\n")
        for label, row in zip(classes, cm):
            f.write(f"{label[:8]:8s} " + "  ".join(f"{v:3d}" for v in row) + "\n")

    print(f"Test accuracy: {accuracy:.4f} | Macro F1: {macro_f1:.4f} | Baseline: {baseline_accuracy:.4f}")
    print(f"5-fold CV: {cv_scores.mean():.4f} +/- {cv_scores.std():.4f}")
    print(f"Inference: {inference_ms_per_invoice:.4f} ms/invoice")
    print(f"Model saved -> {MODEL_DIR / 'invoice_classifier.joblib'}")


if __name__ == "__main__":
    main()
