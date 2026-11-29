import csv

# constantes (niveau module)
str_fichier_entree = "input.csv"
str_fichier_sortie = "output.csv"
csv_heures = [
    "nom,heures_travaillées",
    "Pierre Durand,35",
    "Marie Dupont,40",
    "Jean Martin,30",
]

def creation_csv(filename):
    with open(filename, 'w', encoding='utf-8', newline='') as f:
        for line in csv_heures:
            f.write(line + '\n')
    print(f"Le fichier '{filename}' a été créé avec succès.")

def lecture_csv(filename):
    with open(filename, mode='r', newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def calculer_salaire(heures, taux=15):
    return heures * taux

def transformer_data(data):
    """Transformation : ajoute le salaire à chaque dict."""
    result = []
    for item in data:
        result.append({
            'nom': item['nom'],
            'salaire': calculer_salaire(int(item['heures_travaillées'])),
        })
    return result

def ecriture_csv(filename, data, separateur=','):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter=separateur)
        w.writerow(['nom', 'salaire'])
        for row in data:
            w.writerow([row['nom'], row['salaire']])
    print(f"Le fichier '{filename}' a été créé avec succès.")

def main():
    creation_csv(str_fichier_entree)
    dict_data_a_modif = lecture_csv(str_fichier_entree)
    dict_data_final = transformer_data(dict_data_a_modif)
    ecriture_csv(str_fichier_sortie, dict_data_final, ';')

if __name__ == "__main__":
    main()