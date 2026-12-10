
from depenses import ajouter_depense, modifier_depense

depenses = []

ajouter_depense(depenses)

print("\nDépense avant modification :")
print(depenses)

try:
    numero = int(input("\nNuméro de la dépense à modifier : "))
    modifier_depense(depenses, numero)

except ValueError:
    print("Erreur : le numéro doit être un nombre entier.")

print("\nDépense après modification :")
print(depenses)