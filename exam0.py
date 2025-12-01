def longueur_dernier_mot(s: str) -> int:
    mots = s.strip().split()
    if not mots:
        return 0
    return len(mots[-1])
s = input("Entrez un un texte : ")
print(longueur_dernier_mot(s))        
