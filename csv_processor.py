import csv

from log_processor import DataProcessor

class CsvProcessor(DataProcessor):
    def analyze(self):
        counts = {}
        with open(self.path, encoding = 'utf-8', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                level = row['level']
                counts[level] = counts.get(level, 0) + 1
        return counts