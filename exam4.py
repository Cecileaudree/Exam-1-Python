def incremente_digits(digits: list[int]) -> list[int]:
    n = len(digits)
    for i in range(n - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits

# Saisie utilisateur
s = input("Entrez les chiffres séparés par des espaces : ")
digits = [int(x) for x in s.strip().split()]
print(incremente_digits(digits))