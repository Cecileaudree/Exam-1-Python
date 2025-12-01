def romain_vers_entier(s: str) -> int:
    valeurs = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    prev = 0
    for c in reversed(s):
        val = valeurs[c]
        if val < prev:
            total -= val
        else:
            total += val
        prev = val
    return total

# Saisie utilisateur
s = input("Entrez un chiffre romain : ")
print(romain_vers_entier(s))