import google.generativeai as genai

genai.configure(api_key="YAHAN_APNI_KEY")

model = genai.GenerativeModel("gemini-2.5-flash")

print("Maths Dost AI Ready Hai!")
