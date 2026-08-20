import csv


class FeedbackProcessor:
    def __init__(self, path):
        self.path = path

    def load(self):
        with open(self.path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                yield row

    def stats(self):
        lengths = []
        for row in self.load():
            lengths.append(len(row["content"]))
        return {
            "total": len(lengths),
            "avg_length": round(sum(lengths) / len(lengths), 1),
            "max_length": max(lengths),
            "min_length": min(lengths),
        }