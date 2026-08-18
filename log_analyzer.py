import time 

def timeit(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f'耗时{time.time() - start:.3f}秒')
        return result
    return wrapper

def read_lines(path):
    with open(path, encoding="utf-8") as f:
        yield from f

@timeit
def analyze_log(path):
    counts = {}
    for line in read_lines(path):
        parts = line.split()
        level = parts[2]
        counts[level] = counts.get(level, 0)+1
    return counts

if __name__ == '__main__':
    result = analyze_log("app.log")
    for level, count in result.items():
        print(f"{level}: {count}")