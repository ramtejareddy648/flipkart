from flask import render_template,Response,request,Flask
from src.vector_store import VectorStore
from prometheus_client import Counter,generate_latest
from src.rag_chain import RagChain
import os
from dotenv import load_dotenv
load_dotenv()

REQUEST_COUNT = Counter("http_requests_total" , "Total HTTP Request")

def get_app():
    
    app=Flask(__name__)
    vector=VectorStore()
    vector_store=vector.get_vector(vector_exits=True)
    rag_class=RagChain(vector_store)
    rag_chain=rag_class.get_chain()
    
    @app.route("/")
    def index():
        REQUEST_COUNT.inc()
        return render_template('index.html')
    
    
    @app.route("/get" , methods=["POST"])
    def get_response():
        
        user_input = request.form["msg"]
        
        reponse = rag_chain.invoke(
            {"input" : user_input},
            config={"configurable" : {"session_id" : "user-session"}}
        )["answer"]
        
        return reponse
        
    @app.route("/metrics")
    def metrics():
        return Response(generate_latest(), mimetype="text/plain")
        
        
    return app

    
    



if __name__=="__main__":
    app = get_app()
    app.run(host="0.0.0.0",port=5000,debug=True)