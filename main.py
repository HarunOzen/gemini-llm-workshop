import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

#.env dosyasını yükle
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")

if not google_api_key:
 print("Api key is not found")

model = ChatGoogleGenerativeAI(
 model="gemini-2.5-flash"
)

promt=ChatPromptTemplate(
[
    ("system",
    "Sen teknik konuları anlatan bir eğitim asistanısın."),
    ("human",
     """Konu: {topic}""" ),
        
]
 
)

messages = promt.format_messages(
 topic="Büyük dil modelleri nedir, bir cümle ile cevap ver")

#promtu modele gönder
response = model.invoke(messages)

print(response.content)