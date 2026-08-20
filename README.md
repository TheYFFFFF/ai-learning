# 数据分析 API

一个用 FastAPI 实现的数据分析服务，支持统计日志文件和 CSV 文件中的级别分布。

## 功能

- 统计日志文件中的 INFO / WARNING / ERROR 数量
- 统计 CSV 文件中的级别分布
- 通过 HTTP 接口返回统计结果
- 使用 pytest 保证核心逻辑正确
- 统计客户反馈 CSV 数据
- 使用大模型对客户反馈自动分类
## 技术栈

- Python
- FastAPI
- pytest

## 快速开始

1. 创建虚拟环境

   python -m venv .venv
   .venv\Scripts\activate

2. 安装依赖

   pip install fastapi "uvicorn[standard]" pytest

3. 启动服务

   uvicorn main:app --reload

4. 访问接口

   - http://127.0.0.1:8000/analyze/log
   - http://127.0.0.1:8000/analyze/csv
   - http://127.0.0.1:8000/docs
   - http://127.0.0.1:8000/feedback/stats
   - http://127.0.0.1:8000/feedback/classify

返回示例：

```json
{
  "INFO": 4,
  "ERROR": 2,
  "WARNING": 2
}
```

## 测试

python -m pytest

## 项目结构

- main.py  FastAPI 入口
- log_processor.py  日志分析
- csv_processor.py  CSV 分析
- test_log_analyzer.py  日志分析测试
- test_csv_processor.py  CSV 分析测试
- feedback_processor.py  客户反馈统计
- classifier.py  客户反馈分类