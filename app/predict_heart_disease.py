import pickle
import numpy as np
import pandas as pd
import xgboost as xgb

def load_model(path=r'models\xgb_heart_model_FINAL1.pkl'):
    with open(path, 'rb') as file:
        return pickle.load(file)

def predict(features_dict):
    model = load_model()

    # Convert dict to DataFrame with correct feature names
    features_df = pd.DataFrame([features_dict])

    # Convert to DMatrix (keeps feature names)
    dmat = xgb.DMatrix(features_df, feature_names=features_df.columns.tolist())

    prediction = model.predict(dmat)[0]
    return int(round(prediction))
