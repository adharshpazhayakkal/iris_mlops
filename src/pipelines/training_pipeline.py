import os
import joblib

from src.data.ingestion import ingest_data
from src.data.validation import validate_data
from src.data.transformation import transform_data
from src.models.train import train_model
from src.utils.config import read_yaml


def run_training_pipeline():
    # Load config
    paths = read_yaml("configs/paths.yaml")
    artifact_root = paths["artifacts"]["root"]
    model_dir = paths["artifacts"]["model_dir"]
    preprocessor_dir = paths["artifacts"]["preprocessor_dir"]

    # Create artifact directories
    os.makedirs(model_dir, exist_ok=True)
    os.makedirs(preprocessor_dir, exist_ok=True)

    # Ingest data
    df = ingest_data()

    # Validate data
    validate_data(df)

    # Transform data
    X, y, scaler = transform_data(df)

    # Train model
    model = train_model(X, y)

    # Save artifacts
    joblib.dump(model, os.path.join(model_dir, "model.joblib"))
    joblib.dump(scaler, os.path.join(preprocessor_dir, "scaler.joblib"))

    print("Training pipeline completed successfully.")
