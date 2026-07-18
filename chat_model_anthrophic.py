from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')  # no 'models/' prefix needed, no '-preview'
result = model.invoke('What is the capital of Pakistan')
print(result.content)
