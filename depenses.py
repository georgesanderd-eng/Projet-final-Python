
def ajouter_depense(depenses):
    print("\n--- AJOUT D'UNE DÉPENSE ---")

    numero = max(
        [depense["numero"] for depense in depenses],
        default=0
    ) + 1

    while True:
        try:
            montant = float(input("Montant : "))
            if montant > 0:
                break
            print("Le montant doit être positif.")
        except ValueError:
            print("Veuillez entrer un montant valide.")

    categorie = input("Catégorie : ").strip()
    date = input("Date (AAAA-MM-JJ) : ").strip()
    description = input("Description : ").strip()

    nouvelle_depense = {
        "numero": numero,
        "montant": montant,
        "categorie": categorie,
        "date": date,
        "description": description
    }

    depenses.append(nouvelle_depense)

    print("Dépense ajoutée avec succès !")
    return depenses
