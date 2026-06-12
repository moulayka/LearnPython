# Étape 1 : Générer des nombres
def generer_nombres(limit: int):
    """Génère une séquence de nombres."""
    for i in range(limit):
        yield i
        print(f"  [Générateur 1] Produit: {i}")

# Étape 2 : Filtrer les nombres pairs
def filtrer_pairs(source):
    """Ne laisse passer que les nombres pairs."""
    for nombre in source:
        if nombre % 2 == 0:
            yield nombre
            print(f"  [Générateur 2] Filtre pair: {nombre}")

# Étape 3 : Élever au carré
def elever_au_carre(source):
    """Met au carré chaque nombre."""
    for nombre in source:
        resultat = nombre ** 2
        yield resultat
        print(f"  [Générateur 3] Carré de {nombre} = {resultat}")

# --- Assemblage du pipeline ---
print("--- Pipeline de traitement ---")
pipeline = generer_nombres(10)
pipeline = filtrer_pairs(pipeline)
pipeline = elever_au_carre(pipeline)

print("\nRésultats finals:")
for valeur in pipeline:
    print(f">>> Résultat: {valeur}\n")