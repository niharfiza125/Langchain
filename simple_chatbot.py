from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')
chat_history = []
while True:
    user_input = input('You : ')
    chat_history.append(user_input)
    if user_input == "exit":
        break
    
    result = model.invoke(chat_history)
    chat_history.append(result.content)
    content = result.content
    
    if isinstance(content, list):
        content = ''.join(b.get('text', '') for b in content if isinstance(b, dict))
    
    print("AI : ", content)
    
print(chat_history)