import pandas as pd
from src.pipelines.inference_pipeline import run_inference_pipeline

# Example input (same columns as training, without target)
sample_input = pd.DataFrame(
    [[5.1, 3.5, 1.4, 0.2]],
    columns=[
        "sepal length (cm)",
        "sepal width (cm)",
        "petal length (cm)",
        "petal width (cm)",
    ],
)

predictions = run_inference_pipeline(sample_input)
print("Prediction:", predictions)