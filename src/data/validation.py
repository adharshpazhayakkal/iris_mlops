def validate_data(df):
    """
    Validates the Iris dataset.
    """

    # 1. Check if DataFrame is empty
    if df.empty:
        raise ValueError("DataFrame is empty")

    # 2. Expected columns in Iris dataset
    expected_columns = [
        "sepal length (cm)",
        "sepal width (cm)",
        "petal length (cm)",
        "petal width (cm)",
        "target"
    ]

    # 3. Check column presence
    missing_columns = set(expected_columns) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # 4. Check for missing values
    if df.isnull().sum().any():
        raise ValueError("DataFrame contains missing values")

    return True


