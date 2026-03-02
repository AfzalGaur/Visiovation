import google.generativeai as genai

genai.configure(api_key="AIzaSyAF91Zt7ZzND-Ml7yjTUyG5agl5h1oU5R0")

for m in genai.list_models():
    print(m.name)
