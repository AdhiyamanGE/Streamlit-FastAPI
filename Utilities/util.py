import os

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import json
from langchain_core.documents import Document

# from dotenv import load_dotenv


def first_chunk_embed_store(input_data, chroma_persist_dir="chroma_db"):
    print(input_data)
    texts = [
        f"Title: {item['title']}\nDescription: {item['description']}\nResolution: {item['resolution']}"
        for item in input_data
    ]
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = []
    for text in texts:
        chunks.extend(text_splitter.split_text(text))

    # # Embeddings and store
    hf_embedding_model = "sentence-transformers/all-MiniLM-L6-v2"
    embeddings = HuggingFaceEmbeddings(model_name=hf_embedding_model)

    vectordb = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory=chroma_persist_dir,
    )

    # vectordb.persist()  # not needed as from_documents persists by default
    print(f"✅ Stored {len(chunks)} chunks in Chroma at {chroma_persist_dir}")
    count = vectordb._collection.count()
    return count
    # return None


def check_store_count():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectordb = Chroma(persist_directory="chroma_db", embedding_function=embeddings)
    count = vectordb._collection.count()
    print(f"Vector store contains {count} vectors.")


def similarity_search(query, top_k=3):

    # Use the same embeddings model as the vector store
    hf_embedding_model = (
        "sentence-transformers/all-MiniLM-L6-v2"  # match this with your embedder
    )
    embeddings = HuggingFaceEmbeddings(model_name=hf_embedding_model)

    vectordb = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings,
    )
    # # Embed the query
    query_embedding = embeddings.embed_query(query)
    # print(f"Query: {query}")
    # print(f"Query embedding: {query_embedding}")
    # Perform similarity search on vector store
    results = vectordb.similarity_search_by_vector(query_embedding, k=top_k)

    # `results` is a list of Document objects (chunks) most similar to the query
    response_text = "\n\n".join(doc.page_content for doc in results)
    return response_text


if __name__ == "__main__":
    # pdf_folder_path = os.path.join(os.getcwd()) + "\\SOPs\\PDF"
    # print(pdf_folder_path)
    # first_chunk_embed_store(pdf_folder_path)
    # check_store_count()
    results = similarity_search("I am not able to login. Help me out")
    # print(results)
    # for i, doc in enumerate(results):
    #     print(f"\n--- Result {i+1} ---")
    #     print(doc.page_content)
