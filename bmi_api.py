from fastapi import FastAPI
from llm_client import client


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


@app.get("/body_fat")
def body_fat(gender: str, age: int, height: float, weight: float):
    resp = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[
            {"role":"user","content": f"根据以下信息计算体脂率：性别={gender}, 年龄={age}, 身高={height}, 体重={weight}"},
        ],
    )
    return {"answer": resp.choices[0].message.content}