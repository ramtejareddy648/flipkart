from langchain_groq import ChatGroq
from langchain.chains import create_history_aware_retriever,create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.chat_history import BaseChatMessageHistory
from src.config import Config


class RagChain:
    def __init__(self,vector_store):
        self.vector_store=vector_store
        self.llm=ChatGroq(model=Config.RAG_MODEL,temperature=0.4)
        self.chat_history={}
    
    
    def _chathistory(self,sessio_id:str)-> BaseChatMessageHistory:
        if sessio_id not in self.chat_history:
            self.chat_history[sessio_id]=ChatMessageHistory()
        
        return self.chat_history[sessio_id]
    
    
    def get_chain(self):
        
        reteiever=self.vector_store.as_retriever(search_kwargs={"k":3})
        context_prompt = ChatPromptTemplate.from_messages([
            ("system", "Given the chat history and user question, rewrite it as a standalone question."),
            MessagesPlaceholder(variable_name="chat_history"), 
            ("human", "{input}")  
        ])

        qa_prompt = ChatPromptTemplate.from_messages([
            ("system", """You're an e-commerce bot answering product-related queries using reviews and titles.
                          Stick to context. Be concise and helpful.\n\nCONTEXT:\n{context}\n\nQUESTION: {input}"""),
            MessagesPlaceholder(variable_name="chat_history"), 
            ("human", "{input}")  
        ])
        
        history_chain=create_history_aware_retriever(self.llm,reteiever,context_prompt)
        
        stuff_chain=create_stuff_documents_chain(self.llm,qa_prompt)
        
        rag_chain=create_retrieval_chain(history_chain,stuff_chain)
        
        return RunnableWithMessageHistory(
            rag_chain,
            self._chathistory,
            input_messages_key='input',
            history_messages_key='chat_history',
            output_messages_key='answer'
        )


        
        
        