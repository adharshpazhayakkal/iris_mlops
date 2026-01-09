from fastapi import FastAPI
import pandas as pd
from pydantic import BaseModel

from src.pipelines.inference_pipeline import run_inference_pipeline

app = FastAPI()


class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float


@app.post("/predict")
def predict(data: IrisInput):
    input_df = pd.DataFrame(
        [[
            data.sepal_length,
            data.sepal_width,
            data.petal_length,
            data.petal_width
        ]],
        columns=[
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)",
        ]
    )

    prediction = run_inference_pipeline(input_df)
    return {"prediction": int(prediction[0])}
