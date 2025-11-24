from fastapi import FastAPI, Form

app = FastAPI()


@app.post("/search")
def submit_form(user_prompt: str = Form(...)):
    return {"user_query": user_prompt}
