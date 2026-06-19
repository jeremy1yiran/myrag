# 杨一先生 - AI面试助理 💼

基于RAG技术的智能简历问答系统，帮助面试官快速了解候选人背景。

## ✨ 核心特性

- 🤖 **智能问答**: 基于简历内容的精准回答
- 🎯 **第三人称**: 专业的面试助理角色
- 🧠 **边界智能**: IT技能未提及时给予积极评价
- 💬 **上下文记忆**: 支持多轮对话
- ⚡ **实时响应**: 平均5-6秒响应时间

## 🚀 快速开始

### 本地运行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置环境变量（.env文件）
OPENAI_API_KEY=your-api-key
OPENAI_BASE_URL=https://api.fe8.cn/v1

# 3. 启动应用
streamlit run app.py
```

### Streamlit Cloud部署

在Streamlit Cloud的Secrets中配置：

```toml
OPENAI_API_KEY = "your-api-key"
OPENAI_BASE_URL = "https://api.fe8.cn/v1"
```

## 📦 技术栈

- **框架**: Streamlit
- **语言**: Python 3.11
- **模型**: GPT-4o-mini
- **向量检索**: text-embedding-ada-002 + 余弦相似度

## 🎯 智能边界策略

### IT技能问题（简历未提及）
```
问："他会Java吗？"
答："简历中没有直接提及，但凭借他在AI和技术领域的深厚经验，上手不会很慢"
```

### 非IT问题（简历未提及）
```
问："他会做饭吗？"
答："简历中没有提及这方面的经验"
```

## 📊 性能指标

- 知识库: 51个文档片段
- 平均响应: 5.6秒
- 检索准确率: 高

## 📄 项目结构

```
myrag/
├── app.py                      # Streamlit主程序
├── rag_engine.py              # RAG核心逻辑
├── AI产品经理-杨一.md          # 简历知识库
├── requirements.txt           # 依赖清单
└── README.md                  # 项目文档
```

## 📝 License

MIT License
