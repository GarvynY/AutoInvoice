"""教学小脚本：看一张发票的 TF-IDF 权重最高的词，然后猜类别。"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv(
    r"C:/Users/Administrator/WorkBuddy/5735project/Autoinvoice/data/invoices.csv",
    encoding="utf-8",
)
v = TfidfVectorizer(ngram_range=(1, 2), max_features=800, sublinear_tf=True)
v.fit_transform(df["text"])

row = df.iloc[7]
print("=" * 50)
print("发票原文：")
print(row["text"])
print("=" * 50)

vec = v.transform([row["text"]]).toarray()[0]
top = sorted(zip(v.get_feature_names_out(), vec), key=lambda t: -t[1])[:8]
print("TF-IDF 权重最高的 8 个词/词组：")
for word, weight in top:
    print(f"  {word:24s} {weight:.4f}")

print("=" * 50)
print("先别往下看，猜一下它属于哪一类？")
input("按回车公布答案 ...")
print("真实类别：", row["category"])
