print("--- 1. Création d'une LISTE (tout d'un coup) ---")
# Les crochets [] ordonnent à Python de tout calculer et stocker immédiatement
ma_liste = [x * 2 for x in range(3)]
print("Contenu de la liste :", ma_liste)
print("Type de l'objet :", type(ma_liste))

print("\n--- 2. Création d'un GÉNÉRATEUR (un par un) ---")
# Les parenthèses () ordonnent à Python de préparer une "recette" pour calculer à la demande
mon_generateur = (x * 2 for x in range(3))
print("Contenu du générateur :", mon_generateur)
print("Type de l'objet :", type(mon_generateur))

print("\n--- 3. Consommation du générateur ---")
# C'est ici que le calcul réel se produit, étape par étape
for nombre in mon_generateur:
    print(f"Je reçois la valeur : {nombre}")

#*********************************************************************
# Dictionnaire source (pour l'exemple, il est petit, mais imaginez-le avec 100 000 entrées)
scores = {
    "Alice": 85,
    "Bob": 42,
    "Charlie": 90,
    "Diana": 35
}

# Expression génératrice appliquée à un dictionnaire
# Elle ne crée pas une nouvelle liste en mémoire, mais une "recette" de filtrage
noms_reussite = (nom for nom, note in scores.items() if note >= 50)

print("Type de l'objet :", type(noms_reussite))

# Consommation du générateur
print("\nÉtudiants ayant réussi :")
for nom in noms_reussite:
    print(f"- {nom}")