# Exercice 1 : Récupération des sous titres YouTube
# Le projet consiste à exploiter des API ainsi que l’usage de l’IA pour lire le contenu des
# sous-titres d’une vidéo YouTube, le traduire en Français, si nécessaire et résumer les
# principaux
# Les étapes suggérées de création sont les suivantes :
# 1. Exploiter la vidéo suivante : ‘’https://www.youtube.com/watch?v=vgncj7MJbVU’’
# 2. Extraire l’ID de la vidéo YouTube à partir du lien vidéo à l’aide d’une expression regex.
# 3. Utiliser l’ID de la vidéo pour extraire la transcription à l’aide de ‘’youtube-transcript-
# api’’.
# 4. Dans un premier temps récupérer le texte dans le terminal.
# 5. Ajouter une traduction automatique en français avec le package ‘’deep_translator’’.
# 6. Trouver un modèle existant d’IA (Claude Anthropic ou Hugging Face) permettant de
# synthétiser du texte.
# 7. Exploiter le token pour résumer les principales notions du texte.
# 8. Ajouter une procédure de récupération du résumé dans un fichier au format ‘’txt’’.

import re
from youtube_transcript_api import YouTubeTranscriptApi
from deep_translator import GoogleTranslator

#variables
url_site="https://www.youtube.com/watch?v=vgncj7MJbVU"

def func_get_obj_req(url, encodage="utf-8", delai=10):
    try:
        reponse = requests.get(url, timeout=delai)
        reponse.raise_for_status() # méthode qui déclenche une exception si le code HTTP n'est pas 200
        reponse.encoding = encodage # impose l'utf-8, on aurait pu passer l'encodage en paramètre de la fonction
        return reponse, "OK"
    except requests.exceptions.Timeout:
        return None, "Erreur : délai dépassé"
    except requests.exceptions.HTTPError as e:
        return None, f"Erreur HTTP : {e.response.status_code}"
    except requests.exceptions.ConnectionError:
        return None, "Erreur : connexion impossible"
    except requests.exceptions.RequestException as e:
        return None, f"Erreur : {e}"

def func_write_to_txt_file(filename, data):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for item in data:
                file.write(f"{item}\n")
        return "OK"
    except Exception as e:
        return f"Erreur lors de l'écriture dans le fichier : {e}"

# 2. Extraire l’ID de la vidéo YouTube à 
# partir du lien vidéo à l’aide d’une expression regex.              

def main():
    # strip de l'ID de la vidéo grace aux regex
    regex_pattern = r"v=([a-zA-Z0-9_-]+)"
    str_match = re.search(regex_pattern, url_site)

    if str_match:
        str_video_id = str_match.group(1)
        print(f"L'ID de la vidéo YouTube est : {str_video_id}")
    else:
        print("Aucun ID de vidéo YouTube trouvé dans l'URL.")       
# 3. Utiliser l’ID de la vidéo pour extraire la transcription à l’aide de ‘’youtube-transcript-
# api’’.
    transcript = YouTubeTranscriptApi().fetch(str_video_id)
    print("Langue : " + transcript.language)  # Affiche la langue de la transcription
    # Affiche le texte de la transcription
    print("Transcription :")

# extraire le texte de la transcription pour le traduire en français
    transcript_text = " ".join(entry.text   for entry in transcript)
    # imprime le transcript dans le terminal
#    print(transcript_text)
# 5. Ajouter une traduction automatique en français avec le package ‘’deep_translator’’.
    translated_text = GoogleTranslator(source='auto', target='fr').translate(transcript_text)
    print("Traduction en français :")
    print(translated_text)
# 8. Ajouter une procédure de récupération du résumé dans un fichier au format ‘’txt’’
    texte_erreur = func_write_to_txt_file("transcription_traduite.txt", [translated_text])
    if texte_erreur != "OK":
        print(texte_erreur)
        raise SystemExit    
    
# Modèles inclus : Les modèles de la famille Flash sont 
# gratuits, notamment gemini-3.8-flash et gemini-3.6-flash


if __name__ == "__main__":   main()