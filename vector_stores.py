from langchain_chroma import Chroma
import config_data as config



class VectorStoreService(object):
    def __init__(self, embedding):
        """
        :param embedding: 嵌入模型
        """
        self.embedding = embedding
        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )

    def get_retriever(self, source: str | None = None):
        """返回检索器。source 为入库时的文件名（metadata['source']），可只在指定文档内检索。"""
        search_kwargs: dict = {"k": config.retriever_k}
        if source:
            search_kwargs["filter"] = {"source": source}
        return self.vector_store.as_retriever(search_kwargs=search_kwargs)


if __name__ == "__main__":
    from langchain_community.embeddings import DashScopeEmbeddings
    retriever =VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()
    res=retriever.invoke("我的体重180斤，尺码推荐")
    print(res)

