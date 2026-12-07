import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
MODEL = os.getenv("MODEL","gemma3:1b")
MODEL_PROVIDER = os.getenv("MODEL_PROVIDER","ollama")
llm = init_chat_model(
    model=MODEL,
    model_provider=MODEL_PROVIDER,
    temperature=0.3
)
