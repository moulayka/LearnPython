import itertools

print("--- 1. islice : Tronçonner un itérable ---")
# Prendre uniquement les éléments de l'index 2 à 7
nombres = range(10)
for n in itertools.islice(nombres, 2, 7):
    print(f"  {n}")

print("\n--- 2. chain : Enchaîner plusieurs itérables ---")
# Combiner plusieurs listes en un seul flux
liste1 = [1, 2, 3]
liste2 = ['a', 'b']
liste3 = [True, False]

for element in itertools.chain(liste1, liste2, liste3):
    print(f"  {element}")

print("\n--- 3. cycle : Répéter à l'infini ---")
# Attention : il faut limiter manuellement !
compteur = 0
for couleur in itertools.cycle(['rouge', 'vert', 'bleu']):
    print(f"  {couleur}")
    compteur += 1
    if compteur >= 7:  # On s'arrête après 7 itérations
        break

print("\n--- 4. combinations : Combinaisons ---")
# Toutes les combinaisons de 2 éléments
for combo in itertools.combinations(['A', 'B', 'C', 'D'], 2):
    print(f"  {combo}")

print("\n--- 5. count : Compteur infini ---")
# Génère des nombres infiniment (à partir de 10, pas de 2 en 2)
for i in itertools.islice(itertools.count(10, 2), 5):
    print(f"  {i}")