from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

# 1️⃣ Load PDF
print("📄 Loading PDF...")
loader = PyPDFLoader("document.pdf")
docs = loader.load()

# 2️⃣ Split into chunks
print("✂️ Splitting into chunks...")
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)

# 3️⃣ Create embeddings and vector store
print("🔢 Creating embeddings...")
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(chunks, embeddings)

# 4️⃣ Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 5️⃣ Add memory
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# 6️⃣ Create Conversational RAG Chain
llm = ChatOpenAI(model="gpt-4o-mini")
qa_chain = ConversationalRetrievalChain.from_llm(
    llm=llm,
    retriever=retriever,
    memory=memory
)

# 7️⃣ Chat Loop
print("\n🤖 Chat with your PDF! Type 'quit' to exit.\n")

while True:
    query = input("You: ")
    
    if query.lower() == "quit":
        print("👋 Goodbye!")
        break
    
    result = qa_chain.invoke({"question": query})
    print(f"Bot: {result['answer']}\n")
