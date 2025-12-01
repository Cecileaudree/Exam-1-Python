def score_chaine(s: str) -> int:
    score = 0
    for i in range(1, len(s)):
        score += abs(ord(s[i]) - ord(s[i-1]))
    return score

# Exemples d'utilisation
s = input("Entrez une chaîne : ")
print("Score :", score_chaine(s))   