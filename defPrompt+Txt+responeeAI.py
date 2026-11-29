import os
from openai import OpenAI

def interroger_modele(
    prompt: str,
    texte: str | None = None,
    modele: str = "llama-3.3-70b-versatile",
    max_tokens: int = 500,
    temperature: float = 0.7,
) -> str:
    """
    Envoie un prompt (et éventuellement un texte de contexte) au modèle Groq.

    Args:
        prompt     : instruction principale ("Résume ce texte", "Explique...").
        texte      : texte optionnel à traiter (transcription, article…).
        modele     : ID du modèle Groq.
        max_tokens : longueur max de la réponse.
        temperature: créativité (0 = factuel, 1 = créatif).

    Returns:
        La réponse du modèle sous forme de chaîne.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Clé API Groq non trouvée (définir GROQ_API_KEY).")

    client = OpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=api_key,
    )

    # Construit le contenu utilisateur : prompt + texte éventuel
    contenu = prompt
    if texte:
        contenu = f"{prompt}\n\n---\n{texte}"

    response = client.chat.completions.create(
        model=modele,
        messages=[
            {"role": "system", "content": "Tu es un assistant utile. Réponds toujours en français."},
            {"role": "user",   "content": contenu},
        ],
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return response.choices[0].message.content