import pandas as pd 
from langchain_core.documents import Document


class DataConvert:
    def __init__(self,csv_path):
        self.csv_path=csv_path
    
    
    def data_convert(self):
        df=pd.read_csv(self.csv_path)[['product_title','review']]
        
        
        docs=[
            Document(page_content=row['review'] , metadata = {"product_name" : row["product_title"]})
            for _,row in df.iterrows()
        ]
        
        
        return docs