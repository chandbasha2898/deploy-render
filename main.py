from fastapi import FastAPI 


app=FastAPI() 

@app.get('/') 

def get_messages():
    return {
        "message":"sucessfully fetched all !.."
    }