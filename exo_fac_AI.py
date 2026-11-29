import os
from google import genai
from google.genai import types
from google.genai.errors import APIError

def controler_token_et_modele(
    api_key: str | None = None,
    modele: str = "gemini-3.8-flash",   # modèle gratuit recommandé
) -> tuple[bool, str]:
    """
    Vérifie que la clé API est valide et que le modèle demandé est accessible.
    Retourne (succès: bool, message: str).
    """
    # 1. Récupération de la clé (argument > variable d'environnement)
    cle = api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or os.getenv("HF_TOKEN")
    if not cle:
        return False, "❌ Aucune clé API fournie (ni argument, ni GEMINI_API_KEY/GOOGLE_API_KEY)."

    # 2. Initialisation du client
    try:
        client = genai.Client(api_key=cle)
    except Exception as e:
        return False, f"❌ Impossible d'initialiser le client : {e}"

    # 3. Appel de test minimal sur le modèle choisi
    #    (un simple « ping » suffit à valider la clé et l'accès au modèle)
    try:
        response = client.models.generate_content(
            model=modele,
            contents="Réponds simplement par OK.",
            config=types.GenerateContentConfig(
                max_output_tokens=5,      # on limite la sortie
                temperature=0,
            ),
        )
        texte = (response.text or "").strip()
        if texte:
            return True, f"✅ Clé valide et modèle « {modele} » accessible (réponse : {texte!r})."
        else:
            return True, f"✅ Clé valide et modèle « {modele} » accessible (réponse vide)."

    except APIError as e:
        # Erreurs typiques : 400 (modèle inconnu), 401/403 (clé invalide), 429 (quota)
        code = getattr(e, "code", None) or getattr(e, "status_code", None)
        if code in (401, 403):
            return False, f"❌ Clé API invalide ou non autorisée (HTTP {code})."
        if code == 404 or code == 400:
            return False, f"❌ Modèle « {modele} » introuvable ou non accessible avec cette clé (HTTP {code})."
        if code == 429:
            return False, f"⚠️ Clé valide mais quota dépassé (HTTP 429). Réessayez plus tard."
        return False, f"❌ Erreur API (HTTP {code}) : {e}"
    except Exception as e:
        return False, f"❌ Erreur inattendue : {e}"


# --- Exemple d'utilisation ---
if __name__ == "__main__":
    # Méthode 1 : clé en variable d'environnement (recommandé)
    # export GEMINI_API_KEY="AIza..."
    ok, message = controler_token_et_modele()
    print(message)

    # Méthode 2 : clé passée en argument (pour un test rapide)
    # ok, message = controler_token_et_modele(api_key="AIza...")
    # print(message)