import os
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

from huggingface_hub import HfApi

from dotenv import load_dotenv

load_dotenv()


def llm_connect():
    api_key = os.getenv("API_KEY")
    api = HfApi(token=api_key)
    try:
        user_info = api.whoami()
        print(f"✅ Authenticated as: {user_info['name']}")
    except Exception as e:
        print(f"Authentication failed: {e}")
    llm = HuggingFaceEndpoint(
        repo_id="deepseek-ai/DeepSeek-R1",
        provider="together",
        task="text-generation",
        huggingfacehub_api_token=api_key,
    )
    model = ChatHuggingFace(llm=llm)
    if model:
        print(f"✅ Connected to: {model.llm.repo_id} via {model.llm.provider}")
    else:
        print("Connection to the model failed.")
    return model
    # result = model.invoke(user_prompt)
    # print(result)
    # return result.content


if __name__ == "__main__":
    llm_connect()
