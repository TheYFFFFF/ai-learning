import time

def timeit(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"耗时{time.time() - start:.3f}秒")
        return result
    return wrapper


class DataProcessor:
    def __init__(self, path):
        self.path = path

    def analyze(self):
        raise NotImplementedError("子类必须实现 analyze 方法")


class LogAnalyzer(DataProcessor):    # 填空：继承谁？
    def read_lines(self):
        with open(self.path, encoding="utf-8") as f:
            yield from f

    @timeit
    def analyze(self):
        counts = {}
        for line in self.read_lines():
            parts = line.split()
            level = parts[2]
            counts[level] = counts.get(level, 0) + 1
        return counts


if __name__ == "__main__":
    analyzer = LogAnalyzer("app.log")
    result = analyzer.analyze()
    for level, count in result.items():
        print(f"{level}: {count}")



