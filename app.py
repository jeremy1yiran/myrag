import streamlit as st
from rag_engine import RAGEngine

st.set_page_config(page_title="杨一先生 - AI面试助理", page_icon="💼")

@st.cache_resource
def load_rag():
    return RAGEngine()

if 'rag' not in st.session_state:
    st.session_state.rag = load_rag()

if 'messages' not in st.session_state:
    st.session_state.messages = []

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

st.title("💼 杨一先生 - AI面试助理")

col1, col2 = st.columns([6, 1])
with col1:
    st.caption("基于简历的智能问答系统 | 只回答简历中的真实信息")
with col2:
    if st.button("🔄 清空", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_history = []
        st.rerun()

st.markdown("---")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("请输入您的面试问题..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("正在思考..."):
            answer = st.session_state.rag.answer(prompt, st.session_state.chat_history)
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.session_state.chat_history.append({
        "question": prompt,
        "answer": answer
    })
