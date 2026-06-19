import os
import numpy as np
import requests
from dotenv import load_dotenv

load_dotenv()

class RAGEngine:
    def __init__(self, resume_path="AI产品经理-杨一.md"):
        # 使用requests直接调用API，绕过OpenAI库的httpx兼容性问题
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.base_url = os.getenv("OPENAI_BASE_URL")
        self.resume_path = resume_path
        self.chunks = []
        self.embeddings = []
        self.load_resume()

    def load_resume(self):
        with open(self.resume_path, 'r', encoding='utf-8') as f:
            content = f.read()

        sections = content.split('\n\n')
        self.chunks = [s.strip() for s in sections if s.strip()]

        for chunk in self.chunks:
            embedding = self.get_embedding(chunk)
            self.embeddings.append(embedding)

    def get_embedding(self, text):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "input": text,
            "model": "text-embedding-ada-002"
        }
        response = requests.post(
            f"{self.base_url}/embeddings",
            headers=headers,
            json=data,
            timeout=60
        )
        response.raise_for_status()
        return response.json()["data"][0]["embedding"]

    def cosine_similarity(self, a, b):
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    def search(self, query, top_k=3):
        query_embedding = self.get_embedding(query)

        similarities = []
        for i, emb in enumerate(self.embeddings):
            sim = self.cosine_similarity(query_embedding, emb)
            similarities.append((sim, self.chunks[i]))

        similarities.sort(reverse=True, key=lambda x: x[0])
        return [chunk for _, chunk in similarities[:top_k]]

    def is_it_related(self, query):
        it_keywords = ['技术', '编程', '开发', '代码', 'AI', '人工智能', '数据', '算法',
                       '项目', '系统', '平台', '软件', '工程', 'IT', '计算机', '模型',
                       'python', 'java', 'agent', 'rag', 'llm', 'prompt']
        return any(keyword in query.lower() for keyword in it_keywords)

    def answer(self, query, chat_history=[]):
        relevant_chunks = self.search(query, top_k=3)
        context = "\n\n".join(relevant_chunks)

        history_text = ""
        if chat_history:
            history_text = "\n对话历史：\n" + "\n".join([
                f"面试官: {h['question']}\n回答: {h['answer']}"
                for h in chat_history[-3:]
            ])

        system_prompt = """你是杨一先生的AI面试助理。请基于提供的简历内容回答问题。

回答规则：
1. 使用第三人称"杨一先生"
2.帮助杨一先生于HR有礼貌且专业的交流。杨一先生的专业参考他的简历。用模型的能力回答问题。
3. 如果简历中没有相关信息：
   - IT相关问题：说"杨一先生的简历中没有直接提及这方面，但凭借他在AI和技术领域的深厚经验，上手不会很慢"
   - 非IT问题：说"杨一先生的简历中没有提及这方面的经验"
"""

        user_prompt = f"""简历内容：
{context}
{history_text}

面试官问题：{query}

请基于简历内容回答。"""

        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": 0.7
            },
            timeout=60
        )
        response.raise_for_status()
        answer = response.json()["choices"][0]["message"]["content"]

        if "没有提及" in answer or "没有相关" in answer:
            if self.is_it_related(query):
                answer += "\n\n不过凭借杨一先生在AI和技术领域的深厚经验，上手不会很慢。"

        return answer
