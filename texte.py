texte = input("Entrez un mot ou une phrase : ")

print("Longueur :", len(texte))
print("Majuscules :", texte.upper())
print("Minuscules :", texte.lower())
print("Inversion :", texte[::-1])

if texte.lower() == texte[::-1].lower():
    print("C'est un palindrome !")
else:
    print("Ce n'est pas un palindrome.")