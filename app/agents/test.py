from google import genai

client = genai.Client(api_key="AIzaSyBg0we0zVVcUP20b3M1t5-5w8t-KLFqW5s")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain how AI works in a few words",
)

print(response.text)