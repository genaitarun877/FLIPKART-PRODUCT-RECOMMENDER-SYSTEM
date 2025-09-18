from langchain_astradb import AstraDBVectorStore
from langchain_huggingface import HuggingFaceEndpointEmbeddings

from flipkart.data_converter import DataConverter
from flipkart.config import Config
from langchain_huggingface import HuggingFaceEmbeddings



class DataIngestor:
    def __init__(self):
        self. embedding = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

       
        self.vstore=AstraDBVectorStore(
             embedding=self.embedding,
             collection_name="flipkart",
             api_endpoint=Config.ASTRA_DB_API_ENDPOINT,
             token=Config.ASTRA_DB_APPLICATION_TOKEN,
             namespace=Config.ASTRA_DB_KEYSPACE
        
          )

    def ingest(self,load_existing=True):
         if load_existing==True:
             return self.vstore
         
         docs=DataConverter("data/flipkart_product_review.csv").convert()


         self.vstore.add_documents(docs)
         return self.vstore
    



