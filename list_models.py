from google import genai

client = genai.Client(api_key="AIzaSyCox-Rsf9lYKtQnpNJFIpoG-qBhZ5JCABw")

for model in client.models.list():
    print(model.name)
