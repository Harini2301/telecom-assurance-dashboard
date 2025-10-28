import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("snmp_data.csv")
df["QoS_Bad"] = (df["latency_ms"] > 250).astype(int)  # 1 = bad QoS

X = df[["latency_ms", "packet_loss", "cpu_usage"]]
y = df["QoS_Bad"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
model = RandomForestClassifier().fit(X_train, y_train)

preds = model.predict(X_test)
print("✅ Model Accuracy:", accuracy_score(y_test, preds))

df["Predicted_QoS_Bad"] = model.predict(X)
df.to_csv("qos_predictions.csv", index=False)
