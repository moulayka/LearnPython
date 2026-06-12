def fibonacci_simule(limit: int):
    a, b = 0, 1
    print(f"[État initial] a={a}, b={b}")

    while a < limit:
        print(f"[Avant yield] a={a}, b={b}")
        yield a
        print(f"[Après yield, mise à jour] a={a}, b={b} -> nouvelle affectation: a={b}, b={a + b}")
        a, b = b, a + b

    print("[Fin de la boucle] Limite atteinte, levée de l'exception StopIteration.")

# --- CONSOMMATION DU GÉNÉRATEUR ---
# On encapsule l'appel dans une boucle 'for' pour déclencher les 'yield'
for valeur in fibonacci_simule(10):
    print(f"--> Valeur reçue : {valeur}\n")