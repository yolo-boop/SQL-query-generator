import google.generativeai as genai

genai.configure(api_key="AIzaSyCJC-zsbH3kddXay31abhfkWLbe-Ee3wAk")

for m in genai.list_models():
    print(m.name)
