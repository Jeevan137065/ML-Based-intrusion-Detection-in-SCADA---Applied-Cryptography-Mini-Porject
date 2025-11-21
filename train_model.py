import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
df = pd.read_csv("dataset.csv")
df = df.dropna()

print("Columns:", df.columns)
print("Rows after dropping NaN:", len(df))

# Encode categorical columns
enc_src = LabelEncoder()
enc_type = LabelEncoder()

df["src_enc"] = enc_src.fit_transform(df["src"])
df["ptype_enc"] = enc_type.fit_transform(df["payload_type"])

# Features + target
X = df[["length", "src_enc", "ptype_enc"]]
y = df["is_attack"].astype(int)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train, y_train)

print("Train accuracy:", model.score(X_train, y_train))
print("Test accuracy:", model.score(X_test, y_test))

# Save model and encoders
joblib.dump(model, "model.joblib")
joblib.dump(enc_src, "enc_src.pkl")
joblib.dump(enc_type, "enc_type.pkl")

print("\nSaved:")
print("- model.joblib")
print("- enc_src.pkl")
print("- enc_type.pkl")
