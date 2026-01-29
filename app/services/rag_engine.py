from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores.pgvector import PGVector
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import ConversationalRetrievalChain
from langchain.prompts import PromptTemplate
from app.config import get_settings
import os

settings = get_settings()


class RAGEngine:
    """LangChain-powered RAG engine with Gemini"""
    
    def __init__(self):
        # Initialize Gemini embeddings
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=settings.google_api_key
        )
        
        # Initialize Gemini LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=settings.google_api_key,
            temperature=0.7,
            convert_system_message_to_human=True
        )
        
        # Vector store connection string
        self.connection_string = PGVector.connection_string_from_db_params(
            driver="psycopg2",
            host=settings.supabase_host,
            port=5432,
            database="postgres",
            user="postgres",
            password=settings.supabase_password
        )
        
        # Text splitter for chunking
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
    
    async def process_document(self, text: str, note_id: str) -> dict:
        """
        Extract text, chunk, and embed document for RAG
        
        Args:
            text: Extracted text from document
            note_id: UUID of the note
            
        Returns:
            dict with chunk count and sample
        """
        # Split into chunks
        chunks = self.text_splitter.split_text(text)
        
        # Create vector store for this note
        vectorstore = PGVector(
            collection_name=f"note_{note_id}",
            connection_string=self.connection_string,
            embedding_function=self.embeddings
        )
        
        # Add chunks to vector store
        await vectorstore.aadd_texts(chunks)
        
        return {
            "chunks_count": len(chunks),
            "sample_chunk": chunks[0] if chunks else ""
        }
    
    async def query_stream(
        self, 
        question: str, 
        note_id: str, 
        history: list = None
    ):
        """
        Query RAG system with streaming response
        
        Args:
            question: User's question
            note_id: UUID of the note to query
            history: Chat history for context
            
        Yields:
            str: Response chunks
        """
        # Get vector store for this note
        vectorstore = PGVector(
            collection_name=f"note_{note_id}",
            connection_string=self.connection_string,
            embedding_function=self.embeddings
        )
        
        # Create custom prompt
        qa_prompt = PromptTemplate(
            template="""You are an AI study assistant helping students understand their course notes.
            
Context from the document:
{context}

Chat History:
{chat_history}

Student's Question: {question}

Provide a clear, educational answer based on the context. If you're not sure, say so.
Don't make up information not present in the context.

Answer:""",
            input_variables=["context", "chat_history", "question"]
        )
        
        # Create RAG chain
        qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=vectorstore.as_retriever(search_kwargs={"k": 5}),
            return_source_documents=True,
            verbose=True,
            combine_docs_chain_kwargs={"prompt": qa_prompt}
        )
        
        # Stream response
        try:
            async for chunk in qa_chain.astream({
                "question": question, 
                "chat_history": history or []
            }):
                if "answer" in chunk:
                    yield chunk["answer"]
        except Exception as e:
            yield f"Error: {str(e)}"
    
    async def semantic_search(
        self, 
        query: str, 
        course_id: str, 
        limit: int = 10
    ) -> list:
        """
        Perform semantic search across all notes in a course
        
        Args:
            query: Search query
            course_id: UUID of the course
            limit: Maximum results
            
        Returns:
            list of matching notes with relevance scores
        """
        # This would query all note collections for the course
        # For now, return placeholder
        return []


# Singleton instance
rag_engine = RAGEngine()
