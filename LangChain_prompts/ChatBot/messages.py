from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_meta import ChatMetaModel
from dotenv import load_dotenv

load_dotenv()

model=ChatMetaModel(model='muse-spark-1.1',temperature=0.5)

messages=[
    SystemMessage(content='You are a Helpful Assitant'),
    HumanMessage(content='Tell Me about Langchain')
]
result=model.invoke(messages)
messages.append(AIMessage(result.text))
print(messages)