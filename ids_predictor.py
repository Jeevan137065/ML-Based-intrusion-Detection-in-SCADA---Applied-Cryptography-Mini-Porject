# ids_predictor.py
# Small wrapper to load the trained model and encoders and provide a predict_attack(packet) function.
import joblib
import numpy as np
import os


MODEL_FILE = "model.joblib"
ENC_SRC = "enc_src.pkl"
ENC_TYPE = "enc_type.pkl"


# Try to load resources; handle missing gracefully
_model = None
_enc_src = None
_enc_type = None


if os.path.exists(MODEL_FILE):
    try:
        model = joblib.load(MODEL_FILE)
    except Exception as e:
        print("Warning: failed to load model.joblib:", e)


if os.path.exists(ENC_SRC):
    try:
        _enc_src = joblib.load(ENC_SRC)
    except Exception as e:
        print("Warning: failed to load enc_src.pkl:", e)


if os.path.exists(ENC_TYPE):
    try:
        _enc_type = joblib.load(ENC_TYPE)
    except Exception as e:
        print("Warning: failed to load enc_type.pkl:", e)




def predict_attack(packet):
    """
    packet: dict with keys 'src', 'payload_type', 'length'
    returns: int 0 (normal) or 1 (attack)
    """
    if _model is None:
        raise FileNotFoundError("IDS model not found: run train_model.py to create model.joblib and encoders.")


# safe encode source and type; unseen labels handled as -1
    try:
        src_enc = int(_enc_src.transform([packet.get("src", "")])[0])
    except Exception:
        src_enc = -1
    try:
        type_enc = int(_enc_type.transform([packet.get("payload_type", "")])[0])
    except Exception:
        type_enc = -1


    X = np.array([[packet.get("length", 0), src_enc, type_enc]])
    pred = _model.predict(X)
    return int(pred[0])