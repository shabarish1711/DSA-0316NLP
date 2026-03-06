import google.generativeai as genai

# Configure with your Gemini API key
genai.configure(api_key="AIzaSyBOjNjzf0LVpFf8unvKUD-gizUalaTilXo")

# Check available models
for m in genai.list_models():
    print(m.name, "→", m.supported_generation_methods)

# Use a supported model (example: gemini-pro if available)
model = genai.GenerativeModel("models/gemini-pro")

prompt = input("Enter prompt: ")
response = model.generate_content(prompt)

print("Generated Text:")
print(response.text)