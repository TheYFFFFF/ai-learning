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

