# feature_extract_and_train.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

CSV_FILE = "dataset.csv"
MODEL_FILE = "model.joblib"

TYPE_MAP = {"sensor": 0, "hmi": 1, "attacker": 2, "unknown": 3}

def load_and_extract(csv_file=CSV_FILE):
    if not os.path.exists(csv_file):
        raise FileNotFoundError(f"{csv_file} not found. Run the simulation to generate dataset.")
    df = pd.read_csv(csv_file)
    # Basic cleaning: fill NaNs
    df['payload_type'] = df['payload_type'].fillna('unknown')
    df['value'] = df['value'].fillna(0)
    # Convert value to numeric when possible; non-numeric become 0
    def to_float(x):
        try:
            return float(x)
        except:
            return 0.0
    df['value_num'] = df['value'].apply(to_float)
    # map type
    df['type_id'] = df['payload_type'].map(TYPE_MAP).fillna(3).astype(int)
    X = df[['length','type_id','value_num']].to_numpy()
    y = df['is_attack'].astype(int).to_numpy()
    return X, y, df

def train_and_save(X, y, model_file=MODEL_FILE):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    acc = clf.score(X_test, y_test)
    joblib.dump(clf, model_file)
    print("Model trained. Test accuracy:", acc)
    return clf, acc

if __name__ == "__main__":
    X, y, df = load_and_extract()
    clf, acc = train_and_save(X, y)

