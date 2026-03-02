from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

print("🤖Gemini chat started............\n")

while(True):
    user_input = input("Ask your Question: ")
    
    #exit condtion
    if user_input.lower() in ["exit","quit","bye"]:
       print("chat Ended bye 🙋‍♂️ 🙋‍♂️")
       break


    response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents= user_input
    )

    print(f"🤖Boat Response: ",response.text)
       