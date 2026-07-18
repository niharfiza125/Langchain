from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')
result = model.invoke('What is the capital of Pakistan')

# Handle both plain-string and list-of-blocks responses
if isinstance(result.content, list):
    text = ''.join(block.get('text', '') for block in result.content if isinstance(block, dict))
else:
    text = result.content

print(text)