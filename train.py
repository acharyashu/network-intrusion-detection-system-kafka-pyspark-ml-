import pandas as pd, joblib
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

df = pd.read_csv("data.csv")
X, y = df[["packets", "syn", "ports"]], df["label"]
a, b, c, d = train_test_split(X, y, test_size=0.3, stratify=y, random_state=42)
model = GaussianNB().fit(a, c)
print(classification_report(d, model.predict(b)))
joblib.dump(model, "model.pkl")
