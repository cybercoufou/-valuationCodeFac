import os
from huggingface_hub import InferenceClient
# Appel de la variable d'environnement
HF_TOKEN = os.getenv("HF_TOKEN") or "hf_ton_vrai_token"
client = InferenceClient(token=HF_TOKEN)
# Utilisation d'un modele ouvert et massivement supporte par defaut
model_id = "google/gemma-3-27b-it" #"Qwen/Qwen2.5-7B-Instruct"
try:
    response = client.chat.completions.create(
        model=model_id,
        messages=[
            {"role": "user", "content": "Explique-moi la relativite en une phrase."}
        ],
        max_tokens=100
    )
    print("Réponse :")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Erreur : {e}")
