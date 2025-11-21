import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("dataset.csv")   # Your main project dataset

print("Columns:", df.columns)

# Drop rows with missing values
df = df.dropna()
print("Rows after dropping NaN:", len(df))

# Encode categorical columns
enc_src = LabelEncoder()
enc_type = LabelEncoder()

df["src_enc"] = enc_src.fit_transform(df["src"])
df["ptype_enc"] = enc_type.fit_transform(df["payload_type"])

# Features for IDS
X = df[["length", "src_enc", "ptype_enc"]]
y = df["is_attack"].astype(int)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestClassifier(n_estimators=150)
model.fit(X_train, y_train)

print("Train accuracy:", model.score(X_train, y_train))
print("Test accuracy:", model.score(X_test, y_test))

# Save model + encoders
joblib.dump(model, "model.joblib")
joblib.dump(enc_src, "enc_src.pkl")
joblib.dump(enc_type, "enc_type.pkl")

print("Saved model.joblib, enc_src.pkl, enc_type.pkl")
