from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama.llms import OllamaLLM
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

print("Loading document...")

# Load and split document
loader = TextLoader('speech.txt')  
documents = loader.load()  

splitter = CharacterTextSplitter(
    separator=".", 
    chunk_size=1000, 
    chunk_overlap=50
)
docs = splitter.split_documents(documents)  

print(f"Split into {len(docs)} chunks. Loading embeddings...")

# Create embeddings and vector store
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db = Chroma.from_documents(docs, embeddings)
retriever = db.as_retriever()

print("Initializing LLM...")

# Initialize LLM
llm = OllamaLLM(model="mistral")  

# Create prompt template
template = """Use the following context to answer the question. 
If you cannot find the answer in the context, say "I don't know based on the provided text."

Context: {context}

Question: {question}

Answer:"""

prompt = PromptTemplate(template=template, input_variables=["context", "question"])

# Format documents function
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# Create chain using LCEL (LangChain Expression Language)
chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

print("System ready!\n")

# Query loop
while True:
    query = input("Ask a question about Ambedkar's speech (or 'exit' to quit): ")
    if query.lower() == 'exit':
        print("Goodbye!")
        break
    
    print("\nThinking...")
    answer = chain.invoke(query)
    print("\nAnswer:", answer, "\n")