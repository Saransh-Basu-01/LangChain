from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",  # A model supported by providers
    task="text-generation",
    max_new_tokens=64,
    temperature=0.2,
)
model = ChatHuggingFace(llm=llm)
result = model.invoke("What is the capital of Nepal")
print(result.content)