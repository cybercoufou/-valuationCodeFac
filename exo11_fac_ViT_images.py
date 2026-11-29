import os
import shutil
from huggingface_hub import InferenceClient

# ---------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------
HF_TOKEN = os.getenv("HF_TOKEN") or "hf_ton_vrai_token"
MODEL_ID = "google/vit-base-patch16-224"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOSSIER_IMAGES = os.path.join(BASE_DIR, "mes_images")
DOSSIER_PAR_LABEL = os.path.join(BASE_DIR, "tri_par_label")
DOSSIER_PAR_NATURE = os.path.join(BASE_DIR, "tri_par_nature")
EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp", ".bmp")

client = InferenceClient(token=HF_TOKEN)


# ---------------------------------------------------------------
# 1ere partie : classification + niveau de confiance
# ---------------------------------------------------------------
def classer_image(chemin):
    """Retourne (label principal, score) pour une image."""
    resultats = client.image_classification(chemin, model=MODEL_ID)
    meilleur = max(resultats, key=lambda r: r.score)
    # Le modele renvoie parfois "tabby, tabby cat" -> on garde le 1er nom
    # pour obtenir un nom de dossier propre.
    label = meilleur.label.split(",")[0].strip().replace(" ", "_")
    return label, meilleur.score


def analyser_images():
    if not os.path.isdir(DOSSIER_IMAGES):
        raise FileNotFoundError(f"Dossier introuvable : {DOSSIER_IMAGES}")
    fichiers = sorted(
        (f for f in os.listdir(DOSSIER_IMAGES) if f.lower().endswith(EXTENSIONS)),
        key=str.lower,
    )  # ordre alphabetique des noms
    resultats = []
    for nom in fichiers:
        try:
            label, score = classer_image(os.path.join(DOSSIER_IMAGES, nom))
            resultats.append((nom, label, score))
            print(f"{nom:<25} -> {label:<25} confiance : {score:.2%}")
        except Exception as e:
            print(f"{nom:<25} -> Erreur : {e}")
    return resultats


# ---------------------------------------------------------------
# 2eme partie : rangement par label
# ---------------------------------------------------------------
def ranger(resultats, dossier_racine, cle):
    """Copie chaque image dans dossier_racine/<cle(label)>/."""
    for nom, label, _ in resultats:
        destination = os.path.join(dossier_racine, cle(label))
        os.makedirs(destination, exist_ok=True)
        shutil.copy2(os.path.join(DOSSIER_IMAGES, nom), destination)


# ---------------------------------------------------------------
# 3eme partie : regroupement par nature
# ---------------------------------------------------------------
# Mots-cles (sous-chaines du label ImageNet) -> categorie
NATURES = {
    "animaux": [
        "cat", "dog", "retriever", "terrier", "hound", "shepherd", "poodle",
        "spaniel", "collie", "husky", "bulldog", "chihuahua", "pug", "beagle",
        "tiger", "lion", "leopard", "bear", "wolf", "fox", "horse", "zebra",
        "elephant", "cow", "ox", "sheep", "bird", "eagle", "owl", "parrot",
        "fish", "shark", "snake", "lizard", "frog", "turtle", "monkey",
    ],
    "electronique": [
        "computer", "laptop", "notebook", "keyboard", "mouse", "monitor",
        "screen", "television", "phone", "ipod", "radio", "camera", "printer",
        "modem", "remote_control", "speaker", "joystick",
    ],
    "vehicules": [
        "car", "cab", "taxi", "van", "truck", "bus", "minivan", "jeep",
        "limousine", "wagon", "bicycle", "motor", "scooter", "airplane",
        "airliner", "ship", "boat", "liner", "train", "locomotive",
    ],
}


def nature_du_label(label):
    l = label.lower()
    for nature, mots in NATURES.items():
        if any(m in l for m in mots):
            return nature
    return "autres"


# ---------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------
if __name__ == "__main__":
    print("=== Partie 1 : classification ===")
    resultats = analyser_images()

    print("\n=== Partie 2 : rangement par label ===")
    ranger(resultats, DOSSIER_PAR_LABEL, lambda label: label)
    print(f"Images copiees dans : {DOSSIER_PAR_LABEL}")

    print("\n=== Partie 3 : rangement par nature ===")
    ranger(resultats, DOSSIER_PAR_NATURE, nature_du_label)
    print(f"Images copiees dans : {DOSSIER_PAR_NATURE}")

    # Justification pour 'chien2'
    for nom, label, score in resultats:
        if nom.lower().startswith("chien2"):
            nature = nature_du_label(label)
            print(f"\n'{nom}' : label detecte = '{label}' ({score:.2%}) -> dossier '{nature}'")
            if nature != "animaux":
                print("Justification : ViT classe l'image selon son contenu visuel dominant, "
                      f"pas selon ce que nous attendons. Il a vu '{label}' (objet, decor ou "
                      "race absente de ma liste de mots-cles) et non un animal connu, donc "
                      "l'image n'est pas rangee dans 'animaux'.")
