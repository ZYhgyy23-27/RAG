"""
基于streamlit完成WEB网页上传服务
Streamlit:当代码web页面元素发生变化，则代码重新执行一边
"""

import time

import streamlit as st
from knowledge_base import KnowledgeBaseService

#添加网页标题
st.title("网页更新服务")

#文件上传服务file_uploader
uploader_file=st.file_uploader(
    "请上传TXT文件",
    type=['txt'],
    accept_multiple_files=False, #Flash表示只接受一个文件上传
)



if "service" not in st.session_state:
    st.session_state["service"]=KnowledgeBaseService()

if uploader_file is not None: #如果文件不为空
    #提取文件信息
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024 #转换成KB

    st.subheader(f"文件名{file_name}")
    st.write(f"格式{file_type} ,大小{file_size:.2f} KB ")

    #获取上传文件内容get_value->bytes->decode("utf-8")
    text=uploader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中。。。。。。"):   #在spinner内的代码执行过程中，会有一个转圈动画 with:用来安全打开文件 / 连接，用完自动关闭
        time.sleep(1)
        result=st.session_state["service"].upload_by_str(text,file_name)   #将上传的文件和文件名进行向量化，存入向量数据库中*****
        st.write(result)



