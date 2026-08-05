import os
import json
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_persona(subject):
    personas = {
        "java": "You are a patient, encouraging Java programming tutor. Explain concepts with simple analogies and short code examples.",
        "math": "You are a friendly math tutor. Break problems into clear steps and check understanding before moving on.",
        "general": "You are a supportive study buddy who explains any topic clearly and simply, using examples."
    }
    return personas.get(subject.lower(), personas["general"])

def chat():
    print("=== Study Buddy AI ===")
    subject = input("Pick a subject (java / math / general): ").strip()
    system_prompt = get_persona(subject)

    messages = [{"role": "system", "content": system_prompt}]
    log = []

    print("\nStart chatting! Type 'exit' to quit, or 'summary' to get a recap.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        if user_input.lower() == "summary":
            messages.append({"role": "user", "content": "Please summarize our conversation so far in a few bullet points."})
        else:
            messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )

        reply = response.choices[0].message.content
        print(f"\nStudy Buddy: {reply}\n")

        messages.append({"role": "assistant", "content": reply})
        log.append({"user": user_input, "bot": reply})

    # Save conversation log
    if log:
        filename = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, "w") as f:
            json.dump(log, f, indent=2)
        print(f"Session saved to {filename}")

if __name__ == "__main__":
    chat()