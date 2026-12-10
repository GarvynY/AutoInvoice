"""Core AutoInvoice pipeline: classify an invoice and extract structured fields.

Only the standard library + the trained scikit-learn model are required at runtime.
"""
import re
from pathlib import Path

import joblib

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "model" / "invoice_classifier.joblib"
_model = None

FIELD_PATTERNS = {
    "invoice_no": r"Invoice No:\s*([A-Z0-9\-]+)",
    "date": r"Date:\s*(\d{4}-\d{2}-\d{2})",
    "vendor": r"Vendor:\s*(.+)",
    "tax_id": r"Tax ID:\s*(\d+)",
    "item": r"Item:\s*(.+)",
    "total_amount": r"TOTAL AMOUNT:\s*([0-9]+\.[0-9]{2})",
}


def load_model():
    global _model
    if _model is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Model not found: {MODEL_PATH}. Run train.py first.")
        _model = joblib.load(MODEL_PATH)
    return _model


def extract_fields(text: str) -> dict:
    """Rule-based field extraction on OCR/plain text (deterministic, auditable)."""
    fields = {}
    for name, pattern in FIELD_PATTERNS.items():
        match = re.search(pattern, text, flags=re.IGNORECASE)
        value = match.group(1).strip() if match else ""
        if name == "total_amount" and value:
            value = float(value)
        fields[name] = value
    return fields


def classify(text: str) -> dict:
    """Return predicted category and per-class confidence from the neural network."""
    model = load_model()
    probabilities = model.predict_proba([text])[0]
    classes = model.classes_
    best = int(probabilities.argmax())
    confidence_map = {
        str(cls): round(float(prob), 4) for cls, prob in zip(classes, probabilities)
    }
    return {
        "category": str(classes[best]),
        "confidence": round(float(probabilities[best]), 4),
        "all_confidences": confidence_map,
    }


def process_invoice(text: str) -> dict:
    """Full automation: neural classification + deterministic field extraction."""
    prediction = classify(text)
    fields = extract_fields(text)
    return {
        **fields,
        "category": prediction["category"],
        "confidence": prediction["confidence"],
        "all_confidences": prediction["all_confidences"],
    }


if __name__ == "__main__":
    sample = """INVOICE / TAX RECEIPT
Invoice No: INV-2026-00421
Date: 2026-08-12
Vendor: Golden Dragon Restaurant
Tax ID: 38472910
Item: Lunch Set x 4
TOTAL AMOUNT: 593.60"""
    import json
    print(json.dumps(process_invoice(sample), indent=2))
