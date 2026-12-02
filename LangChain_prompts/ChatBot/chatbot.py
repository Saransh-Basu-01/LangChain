from langchain_meta import ChatMetaModel
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,AIMessage,HumanMessage
load_dotenv()

chat_history=[ 
    SystemMessage(content='You are a helpful assitant')
    ]

model=ChatMetaModel(model='muse-spark-1.1',temperature=0.5)
while True:
    user_input=input('You:')
    chat_history.append(HumanMessage(content=user_input))
    if user_input=='exit':
        break
    result=model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.text))
    print("AI:",result.text)

print(chat_history)