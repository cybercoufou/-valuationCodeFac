import os
import time
from google import genai
from google.genai import types
from google.genai.errors import APIError

def controler_token_et_modele(
    api_key: str | None = None,
    modele: str = "gemini-3.8-flash",   # ✅ nom réel
) -> tuple[bool, str]:
    """
    Vérifie que la clé API est valide et que le modèle demandé est accessible.
    Retourne (succès: bool, message: str).
    """
    # 1. Clé (argument > variables d'environnement Gemini uniquement)
    cle = api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not cle:
        return False, "❌ Aucune clé API fournie (ni argument, ni GEMINI_API_KEY/GOOGLE_API_KEY)."

    # 2. Client
    try:
        client = genai.Client(api_key=cle)
    except Exception as e:
        return False, f"❌ Impossible d'initialiser le client : {e}"

    # 3. Ping avec retry sur 429 / 503
    response = None
    derniere_erreur = None
    for tentative in range(5):
        try:
            response = client.models.generate_content(
                model=modele,
                contents="Réponds simplement par OK.",
                config=types.GenerateContentConfig(
                    max_output_tokens=5,
                    temperature=0,
                ),
            )
            break
        except APIError as e:
            code = getattr(e, "code", None) or getattr(e, "status_code", None)
            derniere_erreur = (code, e)
            if code in (429, 503) and tentative < 4:
                time.sleep(2 ** tentative)   # 1s, 2s, 4s, 8s
                continue
            raise

    if response is None:
        code, e = derniere_erreur
        return False, f"❌ Aucune réponse après 5 tentatives (dernier code : {code})."

    texte = (response.text or "").strip()
    return True, f"✅ Clé valide et modèle « {modele} » accessible (réponse : {texte!r})."


if __name__ == "__main__":
    ok, message = controler_token_et_modele()
    print(message)