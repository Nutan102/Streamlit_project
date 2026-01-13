import google.generativeai as genai

genai.configure(api_key = "AIzaSyBU7Um3M16OZ9ekefdOKD3ZgE9AyrryIeM")

for m in genai.list_models():
    print(m.name)
