import json

from fastapi import FastAPI
from csv_processor import CsvProcessor
from log_processor import LogAnalyzer
from llm_client import client
from classifier import classify_feedback
from feedback_processor import FeedbackProcessor

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, AI Engineer"}

@app.get("/analyze/log")
def analyze_log():
    analyzer = LogAnalyzer("app.log")
    return analyzer.analyze()

@app.get("/analyze/csv")
def analyze_csv():
    processor = CsvProcessor("data.csv")
    return processor.analyze()


SYSTEM_PROMPT = "你是一个乐于助人的AI助手，回答简洁准确。"

@app.get("/chat")
def chat(q: str):
    resp = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": q},
        ],
    )
    return {"answer": resp.choices[0].message.content}

@app.get("/extract")
def extract(text: str):
    resp = client.chat.completions.create(
        model="deepseek-v4-flash",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system", 
                "content": "你是信息抽取助手。请从用户输入中提取json对象，包含以下字段：shop、date、time、people。date 必须是 YYYY-MM-DD 格式，time 必须是 HH:MM 格式。今天是 2026-08-18，请把相对时间换算成具体日期和时间。没有的信息填空字符串或 0。",
            },
            {"role": "user", "content": text},
        ],
    )
    return json.loads(resp.choices[0].message.content)

@app.get("/feedback/stats")
def feedback_stats():
    processor = FeedbackProcessor("feedback.csv")   
    return processor.stats()                 


@app.get("/feedback/classify")
def feedback_classify(text: str):
    return classify_feedback(text)                      