from pydantic import BaseModel, Field


class PredictionInput(BaseModel):
    sepal_length: float = Field(
        ...,
        gt=0,
        le=10,
        description="Sepal length must be greater than 0 and at most 10 cm"
    )

    sepal_width: float = Field(
        ...,
        gt=0,
        le=10,
        description="Sepal width must be greater than 0 and at most 10 cm"
    )

    petal_length: float = Field(
        ...,
        gt=0,
        le=10,
        description="Petal length must be greater than 0 and at most 10 cm"
    )

    petal_width: float = Field(
        ...,
        gt=0,
        le=10,
        description="Petal width must be greater than 0 and at most 10 cm"
    )


class PredictionOutput(BaseModel):
    prediction: int
    confidence: float
    model_version: str
    request_id: str

