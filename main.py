
import pickle
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates

# Load Machine Learning Model
with open("model_health.pkl", "rb") as file:
    model = pickle.load(file)

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/predict")
def predict(
    request: Request,
    age: int = Form(...),
    gender: str = Form(...),
    bmi: float = Form(...),
    children: int = Form(...),
    smoker: str = Form(...),
    region: str = Form(...)
):

    # Input Validation
    if age <= 0:
        error = "Age must be greater than 0."
    elif bmi <= 0:
        error = "BMI must be greater than 0."
    elif children < 0:
        error = "Children cannot be negative."
    else:
        error = None

    
    if error:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "error": error,
            }
        )

    # Convert Gender
    if gender == "female":
        sex = 0
    else:
        sex = 1

    # Convert Smoking Status
    if smoker == "no":
        smoking = 0
    else:
        smoking = 1

    # Make Prediction
    prediction = model.predict([[age, sex, bmi, children, smoking]])

    # Return Prediction Result
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "premium": round(float(prediction[0]), 2),
            "age": age,
            "gender": gender,
            "bmi": bmi,
            "children": children,
            "smoker": smoker,
            "region": region
        }
    )
