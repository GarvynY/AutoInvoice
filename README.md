# AutoInvoice

Neural-network-powered invoice automation — a course project for **MAEG5735 Applied Computational Intelligence**.

**Submitted by:** Wang Jiawei (1155271069)

The project surveys the five algorithms covered by the course tutorials and applies **Neural Network (Tutorial 1)** to an automation task: classifying incoming invoices and extracting structured fields without manual data entry.

## The five surveyed algorithms

| Tutorial | Algorithm | Strength | Why / why not selected |
|---|---|---|---|
| 1 | Neural Network | Learning non-linear patterns from data | **Selected** — best for text classification with abundant tutorials |
| 2 | Fuzzy Logic | Reasoning with imprecise rules | Good for control, weak for high-dimensional text |
| 3 | Simulated Annealing | Global optimisation | Optimiser, not a classifier |
| 4 | Genetic Algorithm | Evolutionary search | Optimiser, not a classifier |
| 5 | Swarm Intelligence | Collective search (PSO/ACO) | Optimiser, not a classifier |

## How it works

1. **Input** — raw invoice text (as if produced by OCR).
2. **Vectorisation** — TF-IDF, 1–2 grams, 800 features.
3. **Classification** — Multi-Layer Perceptron, hidden layers `(64, 32)`, ReLU, Adam.
4. **Field extraction** — deterministic regex for invoice number, date, vendor, tax ID, item, total amount.
5. **Output** — structured CSV row ready for accounting software.

Classification handles the *semantic* decision; regex handles *exact* field extraction. This hybrid keeps the learned part small and the extracted values auditable.

## Results

Measured on a held-out 20% test set (120 invoices) from 600 synthetic invoices across 5 categories, with 18% cross-category wording noise and category-independent tax rates.

| Metric | Value |
|---|---|
| Test accuracy | **99.17%** |
| Macro F1 | 99.17% |
| 5-fold CV accuracy | 97.92% ± 0.93% |
| Majority-class baseline | 20.00% |
| Training time | ~0.9 s |
| Inference per invoice | ~0.06 ms |

## Run it

```bash
pip install scikit-learn pandas numpy joblib python-pptx

python src/generate_data.py     # regenerate the 600-invoice dataset
python src/train.py             # train + evaluate (writes model/ and output/)
python src/app.py --mode demo   # classify one sample invoice
python src/app.py --mode batch  # process all 600 invoices -> output/batch_results.csv
```

Open `demo/index.html` in a browser for the interactive presentation demo.

## Add your demo video link (before submitting)

The final slide has a placeholder video URL. Record your demo, upload it to YouTube, then:

- Double-click `set_video_link.bat`, paste your YouTube URL, press Enter.

Or run manually:

```bash
python src/set_video_link.py "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
```

This rewrites the placeholder on the last slide. Safe to run more than once.

## Files

```
report/AutoInvoice项目报告.pptx  13-slide report (cover has your name / ID)
report/presentation_script.md     3-minute English speaking script
src/generate_data.py              synthetic dataset generator (seed=42)
src/train.py                      MLP training, cross-validation, evaluation
src/invoice_pipeline.py           classification + field extraction API
src/app.py                        command-line application
src/set_video_link.py             fills in the demo video URL
set_video_link.bat                one-click helper for the above
data/invoices.csv                 600 labelled invoices
model/invoice_classifier.joblib   trained model
output/metrics.json               all evaluation numbers
output/evaluation_report.txt      human-readable evaluation
output/batch_results.csv          600 processed invoices
demo/index.html                   interactive browser demo
README.md                         this file
```

## Honest limitations

- The dataset is **synthetic**; it demonstrates the method, not production accuracy.
- OCR errors are not modelled — the input is assumed to be clean text.
- Rule-based extraction fails if invoice layouts change; a production system would need learned sequence labelling.
