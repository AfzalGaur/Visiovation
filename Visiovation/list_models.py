import google.generativeai as genai

genai.configure(api_key="Your Key")

for m in genai.list_models():
    print(m.name)

