from sklearn.preprocessing import StandardScaler
import pandas as pd


def transform_data(df):
    """
    Splits features and target, scales features,
    and returns transformed data and scaler.
    """

    # Separate features and target
    X = df.drop(columns=["target"])
    y = df["target"]

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Convert back to DataFrame for consistency
    X_scaled = pd.DataFrame(X_scaled, columns=X.columns)

    return X_scaled, y, scaler
