import os
from PIL import Image # inutile/pas utilisé
from huggingface_hub import InferenceClient

# 1. Configurer le client API
HF_TOKEN = os.getenv("HF_TOKEN")
client = InferenceClient(
    token=HF_TOKEN,
    model="google/vit-base-patch16-224"
)


def classifier_image(chemin_image: str):
    """Envoie le chemin de l'image directement à l'API."""
    try:
        resultats = client.image_classification(chemin_image)
        top_prediction = resultats[0]
        return top_prediction['label'], top_prediction['score']
    except Exception as e:
        print(f"Erreur lors du traitement de {chemin_image}: {e}")
        return None, None


def analyser_dossier(dossier_images: str, seuil_confiance: float = 0.5):
    """Parcourt un dossier et classifie toutes les images JPG/PNG."""
    if not os.path.exists(dossier_images):
        print(f"Le dossier '{dossier_images}' n'existe pas.")
        return
    extensions_valides = ('.jpg', '.jpeg', '.png', '.webp')
    print(f"\n--- Analyse du dossier : {dossier_images} ---")
    for fichier in os.listdir(dossier_images):
        if fichier.lower().endswith(extensions_valides):
            chemin_complet = os.path.join(dossier_images, fichier)
            label, score = classifier_image(chemin_complet)
            if label and score:
                pct = round(score * 100, 1)
                statut = "Fiable" if score >= seuil_confiance else "Incertain"
                print(f" {fichier:<20} {label} ({pct}%) [{statut}]")


if __name__ == "__main__":
    analyser_dossier("./mes_images", seuil_confiance=0.6)