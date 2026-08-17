from typing import List
from openai import OpenAI

client = OpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama'
)

def generate(query: str, chunks: List[str]) -> str:
    if chunks:
        context = "\n\n".join(chunks)
        prompt = f"""你是一个知识助手。请根据以下参考内容回答用户问题。

参考内容:
{context}

用户问题: {query}

如果参考内容中有相关信息，请基于参考内容回答。如果没有相关信息，请根据你的知识回答。"""
    else:
        prompt = query

    response = client.chat.completions.create(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content