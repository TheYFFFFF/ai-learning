import json

from llm_client import client


def classify_feedback(text: str) -> dict:
    resp = client.chat.completions.create(
        model="deepseek-v4-flash",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": "你是客户反馈分类助手。请从用户输入中提取 json 对象，包含 category、sentiment、reply 三个字段。category 只能是：售后、咨询、投诉、建议。sentiment 只能是：正面、负面、中性。reply 是一句给用户的客服回复。",
            },
            {"role": "user", "content": text},
        ],
    )
    return json.loads(resp.choices[0].message.content)


