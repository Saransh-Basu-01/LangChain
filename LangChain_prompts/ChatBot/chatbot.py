from langchain_meta import ChatMetaModel
from dotenv import load_dotenv

load_dotenv()

model=ChatMetaModel(model='muse-spark-1.1')
while True:
    user_input=input('You:')
    if user_input=='exit':
        break
    result=model.invoke(user_input)
    print("AI:",result.text)