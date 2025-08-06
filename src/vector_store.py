from langchain_astradb import AstraDBVectorStore
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from src.data_convert import DataConvert
from src.config import Config

class VectorStore:
    def __init__(self):
        self.embeddings=HuggingFaceEndpointEmbeddings(model=Config.EMBEDDING_MODEL)
        
        self.vector=AstraDBVectorStore(
            collection_name='flipkart_database',
            embedding=self.embeddings,
            api_endpoint=Config.ASTRA_DB_API_ENDPOINT,
            namespace=Config.ASTRA_DB_KEYSPACE,
            token=Config.ASTRA_DB_APPLICATION_TOKEN
        )
    def get_vector(self,vector_exits=True):
        
        if vector_exits==True:
            return self.vector
        
        
        docs_loader=DataConvert('data/flipkart_product_review.csv')
        docs=docs_loader.data_convert()
        self.vector.add_documents(docs)
        
        return self.vector



            