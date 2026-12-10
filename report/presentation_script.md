# AutoInvoice — 3-minute presentation script (SHORT VERSION)

Total speaking time: **about 2:44**, leaving a 16-second safety buffer.
Pace: **about 100 words per minute** — deliberately slow and easy to say.
Rule: say the words in quotes below. Do not read the slide text aloud. Pause at the end of each line.

---

## 0:00–0:09 — Slide 1, cover

"Good afternoon. I'm Wang Jiawei. Today I present AutoInvoice — a neural network that sorts invoices."

## 0:09–0:14 — Slide 2, roadmap

"My plan: problem, method, results, conclusion."

## 0:14–0:25 — Slide 3, background

"Invoice processing is still manual. A clerk reads, sorts, and types each invoice. Slow, repetitive work."

## 0:25–0:36 — Slide 4, problem

"One invoice takes ninety seconds. A hundred a day means two and a half hours of typing. My goal: automate it."

## 0:36–0:53 — Slide 5, literature survey

"Five tutorial algorithms compared. Three are optimisers, not classifiers; fuzzy logic needs hand-written rules. Only the neural network learns from labelled data — so I chose it."

## 0:53–1:02 — Slide 6, selection

"The task is five-way text classification. A neural network fits; the other four do not."

## 1:02–1:18 — Slide 7, system design

"Four steps: text in; TF-IDF makes eight hundred features; the network picks a category; rules copy exact fields. Network decides the class — rules keep numbers exact."

## 1:18–1:29 — Slide 8, theory

"The model is a multi-layer perceptron: two hidden layers, ReLU, Adam, cross-entropy, and five softmax outputs."

## 1:29–1:44 — Slide 9, setup

"Six hundred synthetic invoices, five classes, eighteen percent noisy wording. Eighty percent trained, twenty percent tested, plus five-fold cross-validation. Baseline: twenty percent."

## 1:44–2:07 — Slide 10, results

"Result: ninety-nine point one seven percent accuracy. Macro F1 is the same; cross-validation is ninety-seven point nine two. That beats the twenty percent baseline easily, and one invoice takes zero point zero four milliseconds."

## 2:07–2:21 — Slide 11, error analysis

"One error: a utilities bill read as catering, due to a food keyword. The data is synthetic and the OCR text is clean — both stated in the report."

## 2:21–2:34 — Slide 12, conclusion

"Three conclusions: the algorithm fits, the system runs end to end, and it cuts typing time and human error."

## 2:34–2:44 — Slide 13, demo and links

"Here is the demo. Video, code and slides are linked on this page. Thank you."

---

## 记忆锚点（中文，不用念出来）

按顺序记这 13 个词，卡壳时看一眼就能接上：

1. 自我介绍 → 2. 计划 → 3. 人工现状 → 4. 时间问题 → 5. 五算法对比 → 6. 选网络 → 7. 四步流程 → 8. 模型结构 → 9. 数据设置 → 10. 结果数字 → 11. 一个错误 → 12. 三点结论 → 13. 演示致谢

## Delivery checklist (rubric alignment)

| Rubric item | How this script covers it |
| --- | --- |
| YouTube link on last page (2.5%) | Slide 13 is the final page and holds the video link first |
| Time within 3 min (2.5%) | Script runs about 2:44 with a 16-second buffer — practise once with a timer |
| English speaking (2.5%) | Short, simple English sentences — easier to pronounce with confidence |
| Logical presentation (2.5%) | Clear order: problem → method → evidence → conclusion |
| Idea and problem (2%) | Slides 3–4 |
| System design (2%) | Slide 7 |
| Technical element (2%) | Slides 5–8 |
| Core impact (2%) | Slides 4 and 12 |
| Results and demo links (2%) | Slides 10–11 and 13 |
