from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain
import tempfile
import os

st.set_page_config(page_title="Chat with PDF", page_icon="📄")
st.header("📄 Chat with your PDF")

# 💾 Session state to remember the chain and history
if "chain" not in st.session_state:
    st.session_state.chain = None
if "history" not in st.session_state:
    st.session_state.history = []

# 📤 File upload
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file is not None:
    # 💾 Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name
    
    # 🔄 Only process if chain doesn't exist yet
    if st.session_state.chain is None:
        with st.spinner("Processing PDF..."):
            # 📄 Load PDF
            loader = PyPDFLoader(tmp_path)
            docs = loader.load()
            
            # ✂️ Chunk
            splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50
            )
            chunks = splitter.split_documents(docs)
            
            # 🔢 Embed and store
            embeddings = OpenAIEmbeddings()
            vectorstore = FAISS.from_documents(chunks, embeddings)
            retriever = vectorstore.as_retriever()
            
            # 🧠 Memory
            memory = ConversationBufferMemory(
                memory_key="chat_history",
                return_messages=True
            )
            
            # 🔗 Create the chain
            llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
            st.session_state.chain = ConversationalRetrievalChain.from_llm(
                llm=llm,
                retriever=retriever,
                memory=memory
            )
        
        # 🧹 Clean up temp file
        os.unlink(tmp_path)
        st.success("PDF loaded! Ask anything below.")
    
    # 💬 Chat interface
    # Display chat history
    for msg in st.session_state.history:
        if msg["role"] == "user":
            st.write(f"**You:** {msg['content']}")
        else:
            st.write(f"**Bot:** {msg['content']}")
    
    # 📝 User input
    user_input = st.text_input("Ask a question about the PDF:")
    
    if st.button("Ask") and user_input:
        # Add user message to history
        st.session_state.history.append({"role": "user", "content": user_input})
        
        # Get response
        with st.spinner("Thinking..."):
            result = st.session_state.chain.invoke({"question": user_input})
            answer = result["answer"]
        
        # Add bot response to history
        st.session_state.history.append({"role": "bot", "content": answer})
        
        # 🔄 Refresh UI
        st.rerun()
