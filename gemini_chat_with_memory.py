from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

print("boat chat started with memory:...\n")


#memory container
memory = []

while(True):
    user_input = input("ask me anything....\n")

    #exit condition
    if user_input.lower() in ["bye","exit","quit"]:
        print("chat ended")
        break

    # user messages ko memory mai add krna
    memory.append({
        "role":"user",
        "parts":[{"text":user_input}]
    })

    response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents= memory
    )

    ai_reply = response.text

    memory.append({
        "role":"model",
        "parts":[{"text":ai_reply}]
    })

    print("Ai reply:...\n",ai_reply)
    print("*"*50)