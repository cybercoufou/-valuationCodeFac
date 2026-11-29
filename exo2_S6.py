import requests,bs4

#variables
url_site="https://books.toscrape.com/index.html"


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

def func_write_to_txt_file(filename, data):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for item in data:
                file.write(f"{item}\n")
        return "OK"
    except Exception as e:
        return f"Erreur lors de l'écriture dans le fichier : {e}"
    
                 
#Récupérer tous les livres présents sur la page dont le prix est inférieur à £20 
# et extraire pour chacun :
# a. Le titre complet.
# b. Le prix.
# c. La disponibilité.
# début main

#Ajouter une fonction permettant de générer un fichier au format ‘’.txt’’ 
# de la récupération obtenue.
def main():

    global reponse_requete_objet, soup_objet
    reponse_requete_objet, texte_erreur = func_get_obj_req(url_site, "utf-8")

    # Fin immédiate si fonction request pas OK
    if texte_erreur != "OK":
        print(texte_erreur)
        raise SystemExit

reponse_requete_objet, texte_erreur = func_get_obj_req(url_site, "utf-8")
# si requête ok, on récupère un bs4 objet représentant le code html de la page web
soup_objet = bs4.BeautifulSoup(reponse_requete_objet.text, "html.parser")

bs_div_livres = soup_objet.select("article.product_pod") # récupère tous les livres de la page
lst_livres = [] # liste pour stocker les livres avec prix < 20

# on boucle
# h3 title = titre du livre
# p.price_color = prix du livre
# p.instock availability = disponibilité du livre
for livre in bs_div_livres:
    titre = livre.h3.a["title"]
    prix = livre.select("p.price_color")[0].string
    dispo_tag = livre.find("p", class_="instock availability")
    disponibilite = dispo_tag.get_text(strip=True) if dispo_tag else None


    
    # on enlève le symbole £ et on convertit en float pour comparaison
    prix_float = float(prix[1:])
    
    if prix_float < 20:
        lst_livres.append(f"Titre: {titre}, Prix: {prix}, Disponibilité: {disponibilite}")  


# écrire la liste dans le fichier texte
texte_erreur = func_write_to_txt_file("livres_moins_de_20.txt", lst_livres)
if texte_erreur != "OK":
    print(texte_erreur)
    raise SystemExit    


if __name__ == "__main__": main()