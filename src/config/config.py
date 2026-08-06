"""Configuration module for Agentic RAG system"""

import os
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain.chat_models import init_chat_model

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for RAG system"""
    
    # API Keys
    HF_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    
    # Model Configuration
    LLM_MODEL = "meta-llama/Llama-3.1-8B-Instruct"
    
    # Document Processing
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    
    # Default URLs
    DEFAULT_URLS = [
        "https://lilianweng.github.io/posts/2023-06-23-agent/",
        "https://lilianweng.github.io/posts/2024-04-12-diffusion-video/"
    ]
    
    @classmethod
    def get_llm(cls):
        """Initialize and return the LLM model"""
        # os.environ["OPENAI_API_KEY"] = cls.OPENAI_API_KEY
        # return init_chat_model(cls.LLM_MODEL)

        llm = HuggingFaceEndpoint(
            repo_id=cls.LLM_MODEL,
            huggingfacehub_api_token=cls.HF_TOKEN,
            task="text-generation",
            max_new_tokens=1024,
            temperature=0.2,
        )

        return ChatHuggingFace(llm=llm)