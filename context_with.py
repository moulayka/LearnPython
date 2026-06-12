print("--- Exemple 1 : Gestion de fichier (le cas classique) ---")

# SANS 'with' (risqué)
# fichier = open('test.txt', 'w')
# fichier.write('Bonjour')
# fichier.close()  # Si une erreur survient avant, le fichier reste ouvert !

# AVEC 'with' (sécurisé)
with open('test.txt', 'w', encoding='utf-8') as fichier:
    fichier.write("Ligne 1\n")
    fichier.write("Ligne 2\n")
# Le fichier est automatiquement fermé ici, même en cas d'erreur

print("Fichier créé avec succès.\n")

# Lecture sécurisée
with open('test.txt', 'r', encoding='utf-8') as fichier:
    for ligne in fichier:
        print(f"  Lu: {ligne.strip()}")

print("\n--- Exemple 2 : Gestion de verrou (threading) ---")
import threading

verrou = threading.Lock()

# Le verrou est acquis au début du bloc 'with' et relâché automatiquement à la fin
with verrou:
    print("  Section critique protégée")
    # Même si une erreur survient ici, le verrou sera relâché
print("  Verrou automatiquement libéré\n")

print("--- Exemple 3 : Créer son propre gestionnaire de contexte ---")


class MonContexte:
    def __enter__(self):
        print("  [Entrée] Initialisation de la ressource")
        return self

    def __exit__(self, type_exception, valeur_exception, traceback):
        print("  [Sortie] Nettoyage de la ressource")
        if type_exception:
            print(f"  [Sortie] Une erreur s'est produite : {valeur_exception}")
        return False  # False signifie qu'on ne supprime pas l'erreur


# Utilisation
with MonContexte() as ctx:
    print("  [Corps] Exécution du code principal")

print("\n--- Exemple 4 : Gestion d'erreur dans le contexte ---")
try:
    with MonContexte() as ctx:
        print("  [Corps] Avant l'erreur")
        raise ValueError("Une erreur simulée")
        print("  [Corps] Après l'erreur (jamais atteint)")
except ValueError:
    print("  [Exception] Erreur attrapée et gérée")