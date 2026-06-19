# Streamlit Cloud 部署指南

## 📋 前置准备

1. ✅ GitHub账号
2. ✅ Streamlit Cloud账号（用GitHub登录）
3. ✅ OpenAI API密钥

## 🚀 部署步骤

### 步骤1: 推送代码到GitHub

```bash
# 在项目目录下
cd E:\workspaces\Skills\myrag

# 初始化git仓库
git init

# 添加所有文件（.gitignore会自动排除.env）
git add .

# 提交
git commit -m "Initial commit: RAG面试助理"

# 在GitHub创建新仓库（名称：myrag）
# 然后关联远程仓库
git remote add origin https://github.com/你的用户名/myrag.git

# 推送
git push -u origin main
```

### 步骤2: 在Streamlit Cloud部署

1. 访问 https://share.streamlit.io
2. 点击 "New app"
3. 填写信息：
   - **Repository**: 选择 `你的用户名/myrag`
   - **Branch**: `main`
   - **Main file path**: `app.py`
4. 点击 "Advanced settings"
5. 添加 **Secrets**:

```toml
OPENAI_API_KEY = "sk-5yy16faE8wwvnyp81IznTiT7N1VGhEckERZBdfJwkYX6zq2k"
OPENAI_BASE_URL = "https://api.fe8.cn/v1"
```

6. 点击 "Deploy!"

### 步骤3: 等待部署完成

- 首次部署需要2-3分钟
- Streamlit会自动安装依赖
- 部署成功后会显示应用URL

## 🌐 访问地址

部署成功后，你的应用地址将是：

```
https://你的用户名-myrag.streamlit.app
```

或者类似：

```
https://myrag-xxxxx.streamlit.app
```

## ⚠️ 注意事项

### API密钥安全
- ✅ **永远不要**将 `.env` 文件提交到GitHub
- ✅ `.gitignore` 已配置排除 `.env`
- ✅ 使用Streamlit Secrets配置敏感信息

### 资源限制
- 免费版限制: 1 GB RAM, 1 CPU
- 适合个人使用和演示
- 首次加载embedding需要时间（约2分钟）

### 自动更新
- 推送新代码到GitHub后，Streamlit会自动重新部署
- 或在Streamlit Cloud Dashboard手动点击"Reboot app"

## 🐛 常见问题

### 1. 部署失败：ModuleNotFoundError
**原因**: requirements.txt缺少依赖  
**解决**: 确认requirements.txt包含所有依赖

### 2. API调用失败
**原因**: Secrets配置错误  
**解决**: 检查Streamlit Secrets中的API密钥格式

### 3. 应用加载慢
**原因**: 首次生成embedding  
**解决**: 正常现象，后续访问会快很多

### 4. 简历内容更新
**步骤**:
1. 本地修改 `AI产品经理-杨一.md`
2. `git add . && git commit -m "更新简历"`
3. `git push`
4. Streamlit自动重新部署

## 📞 获取帮助

- Streamlit文档: https://docs.streamlit.io
- Streamlit社区: https://discuss.streamlit.io
- GitHub Issues: 在你的仓库创建issue

## 🎉 部署成功后

1. 测试所有功能
2. 分享链接给面试官
3. 监控应用运行状态（Streamlit Dashboard）

---

**下一步**: 将链接更新到简历或个人网站！
