from google import genai
import os

client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

while True:
    prompt = input("Enter a prompt (or 'quit' to exit): ")
    if prompt.lower() == 'quit':
        break
    
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=prompt
    )
    print(response.text)
    print("-" * 50)
