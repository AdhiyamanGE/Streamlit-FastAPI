import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import FastAPI, Form
from Utilities.util import similarity_search as retriever


app = FastAPI()


@app.post("/search")
def submit_form(user_prompt: str = Form(...)):
    res = retriever(user_prompt)
    print(res)
    return "hi"
