try:
    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le deuxième nombre : "))
    op = input("Choisissez une opération (+, -, *, /) : ")

    if op == "+":
        print(f"{a} + {b} = {a + b}")
    elif op == "-":
        print(f"{a} - {b} = {a - b}")
    elif op == "*":
        print(f"{a} * {b} = {a * b}")
    elif op == "/":
        if b == 0:
            print("Erreur : division par zéro impossible.")
        else:
            print(f"{a} / {b} = {a / b}")
    else:
        print("Opérateur invalide.")
except ValueError:
    print("Erreur : veuillez entrer des nombres valides.")