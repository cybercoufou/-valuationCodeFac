import requests,bs4

#variables
url_site="https://www.tresfacile.net/le-module-python-requests/"
# attention, ce n'est pas une variable, c'est un objet de type Response
# Méthode requests.get . retourne un objet Réponse avec attributs. 
reponse_requete_objet="" 
# attention, ce n'est pas une variable, c'est un objet de type BeautifulSoup
# objet représentant un document HTML
# méthode select qui prend en paramètre
# un sélecteur CSS, et retourne la liste des éléments HTML 
soup_objet="" 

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

# début main
def main():
    global reponse_requete_objet, soup_objet
url_site = "https://pperpignan.github.io/Python/Exercices/Fichiers/S6/"
reponse_requete_objet, texte_erreur = func_get_obj_req(url_site, "utf-8")

# Fin immédiate si fonction request pas OK
if texte_erreur != "OK":
    print(texte_erreur)
    raise SystemExit

soup_objet = bs4.BeautifulSoup(reponse_requete_objet.text, "html.parser")
#Récupérez les éléments suivants dans le code html et stockez les dans des variables.
#• le titre de la page (<title>)
#• le texte de la balise <h1>
#• les noms et les prix des produits dans la liste (<li>) (les stocker dans une liste)
#• les descriptions des produits dans la liste (<li>) (les stocker dans une liste)

# initialise la liste Nom/Prix
lst_nom_prix=[]
# initialise liste description
lst_desc=[]

str_bs_h1 = soup_objet.h1.string
str_bs_titre = soup_objet.title.string
#sous objet soup_objet, méthode select qui prend en paramètre un sélecteur CSS, et retourne la liste des éléments HTML
bs_li_liste = soup_objet.select("li") 

for li in bs_li_liste:

    str_bs_li_noms_produit = li.h2.string
    lst_nom_prix.append (str_bs_li_noms_produit) 

    str_bs_li_prix_produit = li.select("p")[0].string
    # découpage en tupple avec partition, on récupère la partie
    # après le ":" puis avant le "€", puis on supprime les espaces
    # on peut facilement le transformer en nombre avec float() ou int() si besoin
    str_bs_li_prix_produit=(str_bs_li_prix_produit.partition(":")[2].partition("€")[0].strip())

    lst_nom_prix.append (str_bs_li_prix_produit) 
#   on avance d'un indice dans les "p" pour récupérer la description du produit 
    str_bs_li_desc_produit = li.select("p")[1].string.partition(":")[2].strip()
    lst_desc.append (str_bs_li_desc_produit) 

print("Titre de la page : ", str_bs_titre)
print("Texte de la balise h1 : ", str_bs_h1)
print("Liste des noms et prix des produits : ", lst_nom_prix)
print("Liste des descriptions des produits : ", lst_desc)

if __name__ == "__main__": main()

# hyperlong