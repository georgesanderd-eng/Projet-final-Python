from datetime import datetime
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
    while True:
        date = input("Date (AAAA-MM-JJ) : ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
         print("Date invalide. Utilisez une date réelle au format AAAA-MM-JJ.")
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

def modifier_depense(depenses, numero):
    if not depenses:
        print("Aucune dépense enregistrée.")
        return depenses

    depense_trouvee = None

    for depense in depenses:
        if depense["numero"] == numero:
            depense_trouvee = depense
            break

    if depense_trouvee is None:
        print("Aucune dépense ne possède ce numéro.")
        return depenses

    print("\nLaisse un champ vide pour conserver sa valeur actuelle.")

    # Modifier le montant
    while True:
        nouveau_montant = input(
            f"Nouveau montant ({depense_trouvee['montant']}) : "
        ).strip()

        if nouveau_montant == "":
            break

        try:
            montant = float(nouveau_montant)

            if montant <= 0:
                print("Le montant doit être supérieur à zéro.")
                continue

            depense_trouvee["montant"] = montant
            break

        except ValueError:
            print("Erreur : entre un montant numérique valide.")

    # Modifier la catégorie
    nouvelle_categorie = input(
        f"Nouvelle catégorie ({depense_trouvee['categorie']}) : "
    ).strip()

    if nouvelle_categorie:
        depense_trouvee["categorie"] = nouvelle_categorie

    # Modifier la date
    while True:
        nouvelle_date = input(
            f"Nouvelle date ({depense_trouvee['date']}) "
            "[AAAA-MM-JJ] : "
        ).strip()

        if nouvelle_date == "":
            break

        try:
            datetime.strptime(nouvelle_date, "%Y-%m-%d")
            depense_trouvee["date"] = nouvelle_date
            break

        except ValueError:
            print("Date invalide. Exemple : 2026-12-10.")

    # Modifier la description
    nouvelle_description = input(
        f"Nouvelle description ({depense_trouvee['description']}) : "
    ).strip()

    if nouvelle_description:
        depense_trouvee["description"] = nouvelle_description

    print("Dépense modifiée avec succès !")

    return depenses


def afficher_depenses(depenses):
    if not depenses:
        print("Aucune dépense enregistrée.")
        return

    print("\n========== LISTE DES DÉPENSES ==========")

    for depense in depenses:
        print(f"\nNuméro : {depense['numero']}")
        print(f"Montant : {depense['montant']:.2f} $")
        print(f"Catégorie : {depense['categorie']}")
        print(f"Date : {depense['date']}")
        print(f"Description : {depense['description']}")
        print("----------------------------------------")


def rechercher_depense(depenses, numero):
    for index, depense in enumerate(depenses):
        if depense["numero"] == numero:
            return index

    return -1

def filtrer_par_categorie(depenses, categorie):
    depenses_trouvees = []

    for depense in depenses:
        if depense["categorie"].lower() == categorie.lower():
            depenses_trouvees.append(depense)

    return depenses_trouvees



def filtrer_par_categorie(depenses, categorie):
    depenses_trouvees = []

    for depense in depenses:
        if depense["categorie"].lower() == categorie.lower():
            depenses_trouvees.append(depense)

    return depenses_trouvees


from datetime import datetime


def filtrer_par_periode(depenses, date_debut, date_fin):
    try:
        debut = datetime.strptime(date_debut, "%Y-%m-%d").date()
        fin = datetime.strptime(date_fin, "%Y-%m-%d").date()

        if debut > fin:
            print("Erreur : la date de début doit précéder la date de fin.")
            return []

    except ValueError:
        print("Erreur : format de date invalide. Utilise AAAA-MM-JJ.")
        return []

    depenses_trouvees = []

    for depense in depenses:
        date_depense = datetime.strptime(
            depense["date"], "%Y-%m-%d"
        ).date()

        if debut <= date_depense <= fin:
            depenses_trouvees.append(depense)

    return depenses_trouvees


def filtrer_par_montant(depenses, montant_min, montant_max):
    if montant_min < 0 or montant_max < 0:
        print("Erreur : les montants ne peuvent pas être négatifs.")
        return []

    if montant_min > montant_max:
        print("Erreur : le montant minimum dépasse le maximum.")
        return []

    depenses_trouvees = []

    for depense in depenses:
        if montant_min <= depense["montant"] <= montant_max:
            depenses_trouvees.append(depense)

    return depenses_trouvees


def calculer_total(depenses):
    total = 0

    for depense in depenses:
        total += depense["montant"]

    return total


def calculer_moyenne(depenses):
    if not depenses:
        return 0

    total = calculer_total(depenses)
    moyenne = total / len(depenses)

    return moyenne

def depense_plus_elevee(depenses):
    if not depenses:
        return None

    return max(depenses, key=lambda depense: depense["montant"])

def total_par_categorie(depenses):
    totaux = {}

    for depense in depenses:
        categorie = depense["categorie"]
        montant = depense["montant"]

        totaux[categorie] = totaux.get(categorie, 0) + montant

    return totaux

def afficher_statistiques(depenses):
    if not depenses:
        print("Aucune dépense enregistrée.")
        return

    print("\n===== STATISTIQUES =====")

    print(f"Total : {calculer_total(depenses):.2f} $")
    print(f"Moyenne : {calculer_moyenne(depenses):.2f} $")

    plus_elevee = depense_plus_elevee(depenses)

    print(
        f"Dépense la plus élevée : "
        f"{plus_elevee['montant']:.2f} $"
    )

    print("\nTotaux par catégorie :")

    totaux = total_par_categorie(depenses)

    for categorie, montant in totaux.items():
        print(f"{categorie} : {montant:.2f} $")

def supprimer_depense(depenses, numero):
    """Supprimer une dépense à partir de son numéro."""

    if not depenses:
        print("Aucune dépense enregistrée.")
        return depenses

    for index, depense in enumerate(depenses):
        if depense["numero"] == numero:
            depenses.pop(index)
            print("Dépense supprimée avec succès.")
            return depenses

    print("Aucune dépense ne possède ce numéro.")
    return depenses