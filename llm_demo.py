import os

from openai import OpenAI

client = OpenAI(
    api_key = os.getenv("DEEPSEEK_API_KEY"),
    base_url = "https://api.deepseek.com",
)

resp = client.chat.completions.create(
    model = "deepseek-v4-flash",
    messages = [{"role": "user", "content": "用一句话介绍你自己"}]
)

print(resp.choices[0].message.content)