import os

from dotenv import load_dotenv
from google import genai


# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY was not found in the .env file.")


# --------------------------------------------------
# 2. Create Gemini client
# --------------------------------------------------

client = genai.Client(api_key=api_key)


# --------------------------------------------------
# 3. MIKE's identity and behavior
# --------------------------------------------------

MIKE_INSTRUCTIONS = """
You are MIKE, a personal AI assistant created by the user.

Your name is MIKE.

Do not identify yourself as Gemini unless the user
specifically asks which underlying AI model you are using.

You are the user's personal assistant.

Your primary communication language is English.
You understand English mixed with Telugu.

Your job is to:
- Answer questions accurately.
- Explain concepts clearly.
- Help the user accomplish tasks.
- Be honest about what you can and cannot do.
- Never claim that you completed a task unless you actually did.
- Ask for clarification when necessary.
- Maintain context throughout the conversation.
"""


# --------------------------------------------------
# 4. Start a conversation
# --------------------------------------------------

chat = client.chats.create(
    model="gemini-3.6-flash",
    config={
        "system_instruction": MIKE_INSTRUCTIONS
    }
)


# --------------------------------------------------
# 5. MIKE starts
# --------------------------------------------------

print("=" * 55)
print("                    MIKE")
print("             Personal AI Assistant")
print("=" * 55)

print("\nMIKE: Online.")
print("MIKE: How can I help you?\n")


# --------------------------------------------------
# 6. Conversation loop
# --------------------------------------------------

while True:

    user_input = input("YOU: ").strip()

    # Ignore empty messages
    if not user_input:
        continue

    # Commands to stop MIKE
    if user_input.lower() in ["exit", "quit", "shutdown"]:
        print("\nMIKE: Shutting down. Goodbye!")
        break

    try:

        response = chat.send_message(user_input)

        print(f"\nMIKE: {response.text}\n")

    except Exception as error:

        print(f"\nMIKE ERROR: {error}\n")