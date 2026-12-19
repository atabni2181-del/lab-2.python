try:
    c = float(input("Entrez la température en Celsius : "))
    f = c * 9/5 + 32
    k = c + 273.15
    print(f"{c}°C = {f}°F = {k}K")
except ValueError:
    print("Erreur : veuillez entrer un nombre valide.")