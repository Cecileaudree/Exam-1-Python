def plus_long_palindrome(s: str) -> str:
    n = len(s)
    if n == 0:
        return ""
    start, max_length = 0, 1
    for i in range(n):
        # Vérifie les palindromes impairs
        l, r = i, i
        while l >= 0 and r < n and s[l] == s[r]:
            if (r - l + 1) > max_length:
                start = l
                max_length = r - l + 1
            l -= 1
            r += 1
        # Vérifie les palindromes pairs
        l, r = i, i + 1
        while l >= 0 and r < n and s[l] == s[r]:
            if (r - l + 1) > max_length:
                start = l
                max_length = r - l + 1
            l -= 1
            r += 1
    return s[start:start + max_length]

# Exemples d'utilisation
print(plus_long_palindrome("babad"))  # Affiche "bab" ou "aba"
print(plus_long_palindrome("cbbd"))   # Affiche "bb"