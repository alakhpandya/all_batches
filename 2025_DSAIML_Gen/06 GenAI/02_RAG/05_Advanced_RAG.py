from openai import OpenAI
from dotenv import load_dotenv
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb
import os
from rank_bm25 import BM25Okapi
import numpy as np

# ---------------- LOAD PDF ----------------
pdf_path = "gk-book.pdf"

reader = PdfReader(pdf_path)

document_text = ""

for page in reader.pages:
    document_text += page.extract_text()

print("\nPdf loaded successfully...\n")

# ----------------------- Chunking -----------------------

chunk_size = 1000

chunks = []

for i in range(0, len(document_text), chunk_size):      # i = 0, 1000, 2000, 3000....
    chunks.append(document_text[i : i+chunk_size])

print(f"\nTotal chunks created = {len(chunks)}\n")


# ----------------------- Vector Embedding Model -----------------------

embedding_model = SentenceTransformer(
    model_name_or_path= "all-MiniLM-L6-v2"
    # model_name_or_path= "multi-qa-mpnet-base-cos-v1"
)

print("\nEmbedding Model Instance created\n")


# ----------------- Creating Vector Database with Permanant Storage -----------------

chroma_client = chromadb.PersistentClient()

collection = chroma_client.get_or_create_collection(
    
    name= "enterprise_rag_database"

)
print("Vector database created/retrieved successfully...")


# -------------- Storing Vector Embeddings In Database Along With Metadatas --------------
# for index, chunk in enumerate(chunks):

#     embedding = embedding_model.encode(chunk)

#     collection.upsert(
#         ids= [str(index)],

#         embeddings= [embedding],

#         documents= [chunk],

#         metadatas= [
#             {
#                 "chunk_id" : index
#             }
#         ]
#     )

# print("\nEmbeddings are stored in the vector database successfully...\n")

# ----------------------- BM25 Setup -----------------------

# To perform keyword search, we will first need to identify all the words of each chunk
tokenized_chunks = [chunk.split() for chunk in chunks]

# print("Tokenized Chunks:\n", np.array(tokenized_chunks[0]))

bm25 = BM25Okapi(corpus=tokenized_chunks)

# ----------------------- Conversation Memory -----------------------
messages = [
    {
        "role" : "system",
        "content" : """
        You are a helpful AI document assitant. 
        Your jobs are:
        1. If the message does not contain "context": Understand the question of the user and to create a "question" to feed to the RAG based on whether it is the first question in the conversation or a follow up question.
        2. If the message contains "context": Answer the user's question from the provided context. If answer is not available in the context then try including all the past context that you have in the messages to answer the question. If answer is still not available in the context, simply say: "I could not find the answer in the document(s)."
        """
    }
]


# ------------- OpenAI Agent -------------
load_dotenv()

client = OpenAI(

    base_url= "https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

# ------------- Chat Loop -------------

print("Enterprise RAG Started!!!")
print("Type 'exit' whenever you want to quit.")

while True:
    # ------------- User's Question -------------
    question = input('\n[You] : ')

    if question.lower() == "exit":
        break

    messages.append({
        "role" : "user",

        "content" : f"""
        Convert this question to be fed to the RAG:
        question : {question}
        """
    })

    # ------------- LLM Call -------------
    response = client.chat.completions.create(
        model = "openrouter/free",

        messages = messages
    )

    llm_question = response.choices[0].message.content
    print("Question transformed by LLM for RAG:\n", llm_question)

    # ------------- Vector Embeddings Of question -------------
    question_embedding = embedding_model.encode(llm_question)

    # ------------- Vector Similarity Search -------------
    similarity_result = collection.query(
        query_embeddings= [question_embedding],

        n_results= 5
    )
    # print("Similarity Result:\n", similarity_result["documents"][0])
    similarity_result = similarity_result["documents"][0]
    # print("Similarity Result:\n", np.array(similarity_result))

    # ------------- Keyword Searching -------------
    tokenized_query = llm_question.split()

    bm25_result = bm25.get_top_n(
        query= tokenized_query,

        documents= chunks,

        n= 5
    )
    
    # ------------- Generating Context/Hybrid Search -------------
    final_chunks = list(
        set(similarity_result + bm25_result)
    )
    print("\nFinal number of chunks in the context:", len(final_chunks), "\n")

    # ------------- Re-ranking the chunks in the context -------------



    # ------------- Generating Final Context -------------
    final_context = "\n\n".join(final_chunks)
    
    messages.append({
        "role" : "user",

        "content" : f"""
        question : {question}

        context : {final_context}
        """
    })

    # ------------- LLM Call -------------
    response = client.chat.completions.create(
        model = "openrouter/free",

        messages = messages
    )

    ai_response = response.choices[0].message.content
    messages.append({
        "role" : "assistant",

        "content" : ai_response
    })

    print("[AI Agent]:\n", ai_response, "\n")