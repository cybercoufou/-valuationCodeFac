import os
from google import genai
# gemininfonctionne au 29-11_26
# Recuperation de la cle API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Cle API non trouvee")

# Connexion a Gemini
client = genai.Client(api_key=api_key)

# Premiere question
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explique-moi la relativite en une phrase."
)
print("Reponse de Gemini :")
print(response.text)