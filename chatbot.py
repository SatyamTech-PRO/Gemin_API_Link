from google import genai

client = genai.Client(api_key="AIzaSyDsdwMoo1tS90cv5z22cKZPAG5e9tLLdxo")

print("Gemini Chatbot is running (type 'exit' to quit)")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye ")
        break

    try:
        response = client.models.generate_content(
            model="models/gemini-flash-lite-latest",
            contents=user_input
        )
        print("Chatbot:", response.text)

    except Exception as e:
        print("Error:", e)
