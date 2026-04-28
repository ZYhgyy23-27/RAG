"""
知识库
"""
import os
from importlib.metadata import metadata

import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime



def check_md5(md5_str:str):
    #检查MD5是否已经被处理过了
    #return Flash(md5未被处理)
    if not os.path.exists(config.md5_path): #如果不存在,代表没处理过MD5的值
        open(config.md5_path,'w',encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path,'r',encoding='utf-8').readlines():
            line = line.strip() #处理字符串前后的空格和回车
            if md5_str == line:
                return True
        return False


def save_md5(md5_str:str):
    #将传入的MD5字符串，记录到文件保存
    with open(config.md5_path,'a',encoding='utf-8') as f:
        f.write(md5_str+'\n')     #将MD5写入文件

def get_string_md5(input_string:str,encoding='utf-8'):
    #将传入的字符串转换为MD5字符串

    #将字符串转换成bytes字节数组
    str_bytes = input_string.encode(encoding=encoding)
    #创建MD5对象
    md5_obj = hashlib.md5()     #得到MD5对象
    md5_obj.update(str_bytes)   #更新内容（传入即将要转换的字节数组）
    md5_hex = md5_obj.hexdigest()  #得到MD5的16进制字符串
    return md5_hex

class KnowledgeBaseService(object):

    def __init__(self):
        #如果文件夹不存在则创建,不在跳过
        os.makedirs(config.persist_directory,exist_ok=True)
        self.chroma=Chroma(
            collection_name=config.collection_name,#数据库表名
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory, #数据库本地存储文件夹
        )     #向量存储示例Chroma向量库对象
        self.split=RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size, #分割后的文本段的最大长度
            chunk_overlap=config.chunk_overlap,#连续文本段之间的字符重叠数量
            separators=config.separator,#自然段落划分的符号
            length_function=len,       #使用python自带的len函数做长度的统计依据
        )      #文本分割器对象

    def upload_by_str(self,data:str,filename):
        #将传入的字符串，进行向量化，存入向量数据库中
        #得到传入字符串的MD5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            return "[跳过]内容已经存在在知识库中"

        if len(data)>config.max_split_char_number:
            knowledge_chunks:list[str]=self.split.split_text(data)
        else:
            knowledge_chunks=[data]

        metadata={
            "source": filename,
            "create_time":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator":"小钟",
        }

        self.chroma.add_texts( #内容加载到向量库中
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks],
        )

        save_md5(md5_hex)

        return "[成功]内容已经成功载入向量库"


if __name__ == '__main__':
    service=KnowledgeBaseService()
    r=service.upload_by_str("孙燕姿","testfile")
    print(r)