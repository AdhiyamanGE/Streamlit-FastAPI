from Utilities.llm_connect import llm_connect
from Utilities.util import similarity_search as retriever
import re
from langchain_core.prompts import (
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
    ChatPromptTemplate,
)


def build_chain(chat_prompt):
    llm = llm_connect()
    return (
        (lambda query: {"question": query, "context": retriever(query)})
        | chat_prompt
        | llm
    )


def main(user_question):
    system_template = """You are a knowledgeable assistant. 
    Use ONLY the provided context to answer questions.
    If answer is not in the context, say 'Not enough info'."""
    human_template = """Question: {question}

    Context:
    {context}
    """

    system_prompt = SystemMessagePromptTemplate.from_template(system_template)
    human_prompt = HumanMessagePromptTemplate.from_template(human_template)

    chat_prompt = ChatPromptTemplate.from_messages(
        [
            system_prompt,
            human_prompt,
        ]
    )
    # user_question = "I am not able to login. Help me out"
    chain = build_chain(chat_prompt)
    response = chain.invoke(user_question)  # pass your vectordb here
    # print(response)
    print(response.content)
    solution = re.sub(
        r"<think>.*?</think>", "", response.content, flags=re.DOTALL
    ).strip()
    return solution
