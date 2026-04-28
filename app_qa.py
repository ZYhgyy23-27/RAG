import time
from rag import RagService
import streamlit as st
import config_data as config



st.title("助盲眼镜智能助手")
st.divider()  #分割符

rag_service=RagService()
if "message" not in st.session_state:
    st.session_state["message"] = [{"role":"assistant","content":"你好，有什么可以帮助你"}]

if "rag" not in st.session_state:
    st.session_state["rag"]=RagService()

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])
#用户输入框
prompt=st.chat_input()

if prompt :
    #在页面输出用户的提问
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role":"user","content":prompt})

    ai_res_list=[]
    with st.spinner("AI思考中"):
        res_stream=st.session_state["rag"].chain.stream({"input":prompt},config.session_config)
        #yield:一边算一边返回，一次只返回一个，不占内存
        def capture(generator,cache_list): #将流式输出的存入列表能供历史记录存储
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message("assistant").write_stream(capture(res_stream,ai_res_list))
        st.session_state["message"].append({"role": "assistant", "content":"".join(ai_res_list)})