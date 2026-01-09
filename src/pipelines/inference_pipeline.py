import joblib
import pandas as pd

from src.utils.config import read_yaml


def run_inference_pipeline(input_data: pd.DataFrame):
    # Load paths from config
    paths = read_yaml("configs/paths.yaml")
    model_dir = paths["artifacts"]["model_dir"]
    preprocessor_dir = paths["artifacts"]["preprocessor_dir"]

    # Load artifacts
    model = joblib.load(f"{model_dir}/model.joblib")
    scaler = joblib.load(f"{preprocessor_dir}/scaler.joblib")

    # Apply same transformation as training
    input_scaled = scaler.transform(input_data)

    # Predict
    predictions = model.predict(input_scaled)

    return predictions
