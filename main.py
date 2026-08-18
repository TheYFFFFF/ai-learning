from fastapi import FastAPI

from csv_processor import CsvProcessor
from log_processor import LogAnalyzer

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

import os
from openai import OpenAI

client = OpenAI(
    api_key = os.getenv("DEEPSEEK_API_KEY"),
    base_url = "https://api.deepseek.com",
)

SYSTEM_PROMPT = "你是一个乐于助人的AI助手，回答简介准确。"

@app.get("/chat")
def chat(q: str):
    resp = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=[
            {"role":"system","content": SYSTEM_PROMPT},
            {"role":"user","content": q},
        ],
    )
    return {"answer": resp.choices[0].message.content}