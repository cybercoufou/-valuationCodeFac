import os
from openai import OpenAI

# Récupération de la clé (variable d'environnement recommandée)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("Clé API Groq non trouvée (définir GROQ_API_KEY).")

# Client Groq — compatible OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=GROQ_API_KEY,
)
for m in client.models.list():
    print(m.id)
# Question posée
question = "Explique-moi la relativité en une phrase."

# Appel
response = client.chat.completions.create(
    model="qwen/qwen3.8-27b",   # ou "llama-3.1-8b-instant" (plus rapide)
    messages=[
        {"role": "user", "content": question}
    ],
    max_tokens=150,
    temperature=0.7,
)

# Affichage
print("Réponse de Groq :")
print(response.choices[0].message.content)