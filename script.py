from openai import OpenAI
from PyPDF2 import PdfReader
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if client is None:
    raise ValueError("OPENAI_API_KEY not found in environment variables")

# Load PDF
reader = PdfReader("example.pdf") #make sure you place here the name of required PDF file
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

# Simple terminal chat
print("PDF Chatbot (type 'exit' to quit)")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    prompt = f"""
    You are a helpful assistant. 
    Here is the PDF content: {text[:2000]}  # just first 2000 chars for speed
    User question: {user_input}
    Answer briefly:
    """

    response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": f"You are a helpful assistant. Use the following PDF text to answer questions:\n{text[:2000]}"},
        {"role": "user", "content": user_input}
    ]
)


    print("Bot:", response.choices[0].message.content)