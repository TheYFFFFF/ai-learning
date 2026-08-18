from fastapi import FastAPI

app = FastAPI()

@app.get("/bmi")
def bmi(height: float, weight: float):
    bmi_value = weight / (height / 100) ** 2
    if bmi_value < 18.5:
        category = "偏瘦"
    elif 18.5 <= bmi_value < 24:
        category = "正常"
    elif 24 <= bmi_value < 28:
        category = "偏胖"
    else:
        category = "肥胖"
    return {"bmi": round(bmi_value, 2), "category": category}
