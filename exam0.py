def longueur_dernier_mot(s: str) -> int:
    mots = s.strip().split()
    if not mots:
        return 0
    return len(mots[-1])
print(longueur_dernier_mot("Bonjour tout le monde"))  # Affiche 6
print(longueur_dernier_mot("   Python  "))           # Affiche 6
print(longueur_dernier_mot(" "))   