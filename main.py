
import pickle
with open("model_health.pkl", "rb") as file:
    model = pickle.load(file)
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates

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
        if gender == "female":
            sex = 0
        else:
            sex = 1

        if smoker == "no":
            smoking = 0
        else:
            smoking = 1

        prediction = model.predict([[age, sex, bmi, children, smoking]])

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