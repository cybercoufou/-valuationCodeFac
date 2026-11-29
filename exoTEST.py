import requests
import bs4
import csv
import datetime as dt
from bs4 import BeautifulSoup
#Connexion au site et extraction globale des données
url="https://meteo.francetvinfo.fr/previsions-meteo-france/nice/06000"
page=requests.get(url)
soup=BeautifulSoup(page.content, 'html.parser')
#Invitation à saisir la durée des relevés
#duree=int(input('Saisir la durée des relevés (nombre entier):'))
duree=2
#Récupération et analyse des heures relevées
y=1
durees = soup.find_all('div',{'class':'text-content svelte-18g5g89'})
duree_list = []
for heure in durees:
    if y<=duree:
        heure_actu=dt.datetime.now()
    tps=format(heure_actu,'%H')
    if heure.string =='Maintenant':
        minutes=format(heure_actu,'%M')
    heure_actuelle=tps+'h'+minutes
    duree_list.append(heure_actuelle)
else:
    duree_list.append(heure.string)
y=y+1
#Récupération et troncage des températures relevées
y=0
temperatures = soup.find_all('p',{'class':'temp svelte-18g5g89'})
temps_list = []
for temp in temperatures:
    if y<=duree:
        temps_list.append(temp.text[:4])
y=y+1
#Structure et création du fichier csv d'export
en_tete=['Heure','Température']
with open('Exercice.csv','w') as fichier_csv:
    writer=csv.writer(fichier_csv,delimiter=',')
writer.writerow(en_tete)
for Heure, Température in zip(duree_list,temps_list):
    writer.writerow([Heure,Température])
#affichage de contrôle du résultat dans la console
print(duree_list)
print(temps_list)