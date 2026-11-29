# On souhaite récupérer les températures prévisionnelles pour la ville de Nice, pour une durée
# saisie lors de la consultation, à partir des informations présentes sur le site :
# ‘’https://meteo.francetvinfo.fr/previsions-meteo-france/nice/06000’’
# 1. Créez un fichier nommé ‘’exo4_S6.py’’
# 2. Identifier les balises à analyser dans le fichier HTML où se trouvent les données à
# exploiter (heures et températures).
# 3. Utilisez le module beautifulsoup4 pour extraire les informations nécessaires et
# les stocker dans des variables.
# 4. Remplacer l’appellation ‘’Maintenant’’ par l’heure courante sous la forme
# ‘’heure/minutes’’ (ex : 18h47).
# 5. Proposer à l’utilisateur de saisir la durée des relevés prévisionnels en entrant un nombre
# entier, correspondant aux heures (ex : ‘’ Saisir la durée des relevés (nombre entier) : ‘’)
# 6. Générer un fichier au format csv, contenant les données récupérées.

import requests,bs4

#variables
url_site="https://meteo.francetvinfo.fr/previsions-meteo-france/nice/06000"

def func_write_to_txt_file(filename, data):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for item in data:
                file.write(f"{item}\n")
        return "OK"
    except Exception as e:
        return f"Erreur lors de l'écriture dans le fichier : {e}"
######### fonction requests + erreurs #########
# récupère le code HTML de la page web et 
# le stocke dans l'objet soup_objet en utf-8
# gère les erreurs de la fonction requests.get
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

def main():

    global reponse_requete_objet, soup_objet
    reponse_requete_objet, texte_erreur = func_get_obj_req(url_site, "utf-8")

    # Fin immédiate si fonction request pas OK
    if texte_erreur != "OK":
        print(texte_erreur)
        raise SystemExit

reponse_requete_objet, texte_erreur = func_get_obj_req(url_site, "utf-8")
# si requête ok, on récupère un bs4 objet représentant le code html de la page web
soup_objet = bs4.BeautifulSoup(reponse_requete_objet.content, "html.parser")

url="https://meteo.francetvinfo.fr/previsions-meteo-france/nice/06000"
page=requests.get(url)
soup=bs4.BeautifulSoup(page.content, 'html.parser')


#Invitation à saisir la durée des relevés
#duree=int(input('Saisir la durée des relevés (nombre entier):'))
duree=2
#Récupération et analyse des heures relevées
y=1
durees = soup_objet.find_all('div',{'class':'slider__track svelte-r0x1oq'})# récupère tous les relevés de la page

# sauve le html en texte pour analyse
with open("page_meteo_nice.html", "w", encoding="utf-8") as f:
     f.write(soup.prettify())



if __name__ == "__main__": main()