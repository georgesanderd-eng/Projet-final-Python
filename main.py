from utilisateur import (
    saisir_utilisateur,
    afficher_utilisateur,
    modifier_utilisateur
)

from depenses import (
    ajouter_depense,
    modifier_depense,
    supprimer_depense,
    afficher_depenses,
    rechercher_depense,
    filtrer_par_categorie,
    filtrer_par_periode,
    filtrer_par_montant,
    afficher_statistiques
)

from persistance import (
    sauvegarder_donnees,
    charger_donnees
)
# Chargement des données au démarrage
utilisateur, depenses = charger_donnees()

def afficher_menu():
    print("\n========== GESTION DES DÉPENSES ==========")
    print("1. Gérer le profil utilisateur")
    print("2. Ajouter une dépense")
    print("3. Modifier une dépense")
    print("4. Supprimer une dépense")
    print("5. Afficher toutes les dépenses")
    print("6. Rechercher une dépense")
    print("7. Filtrer les dépenses")
    print("8. Afficher les statistiques")
    print("9. Sauvegarder les données")
    print("0. Quitter")
    print("==========================================")

def gerer_profil(utilisateur):
    while True:
        print("\n====== GESTION DU PROFIL ======")
        print("1. Saisir un profil")
        print("2. Afficher le profil")
        print("3. Modifier le profil")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            saisir_utilisateur(utilisateur)

        elif choix == "2":
            afficher_utilisateur(utilisateur)

        elif choix == "3":
            modifier_utilisateur(utilisateur)

        elif choix == "0":
            break

        else:
            print("Choix invalide. Veuillez réessayer.")

def demander_numero():
    while True:
        try:
            numero = int(input("Numéro de la dépense : "))
            if numero > 0:
                return numero
            print("Le numéro doit être positif.")
        except ValueError:
            print("Veuillez entrer un nombre entier.")

def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            gerer_profil(utilisateur)

        elif choix == "2":
            ajouter_depense(depenses)
        elif choix == "3":
            if not depenses:
                print("Aucune dépense à modifier.")
            else:
                afficher_depenses(depenses)
                numero = demander_numero()
                modifier_depense(depenses, numero)
        elif choix == "4":
            if not depenses:
                print("Aucune dépense à supprimer.")
            else:
                afficher_depenses(depenses)
                numero = demander_numero()
                supprimer_depense(depenses, numero)
        elif choix == "5":
            afficher_depenses(depenses)
        elif choix == "6":
            if not depenses:
                print("Aucune dépense enregistrée.")
            else:
                numero = demander_numero()
                index = rechercher_depense(depenses, numero)

                if index != -1:
                    print("\nDépense trouvée :")
                    print(depenses[index])
                else:
                    print("Aucune dépense trouvée avec ce numéro.")
        elif choix == "7":
            filtrer_depenses_menu(depenses)
        elif choix == "8":
            afficher_statistiques(depenses)
        elif choix == "9":
            sauvegarder_donnees(utilisateur, depenses)

        elif choix == "0":
            sauvegarder_donnees(utilisateur, depenses)
            print("Merci d'avoir utilisé le programme. Au revoir !")
            break

        else:
            print("Choix invalide. Veuillez choisir une option entre 0 et 9.")

def filtrer_depenses_menu(depenses):
    while True:
        print("\n====== FILTRAGE DES DÉPENSES ======")
        print("1. Filtrer par catégorie")
        print("2. Filtrer par période")
        print("3. Filtrer par montant")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            categorie = input("Entrez la catégorie : ")
            resultats = filtrer_par_categorie(depenses, categorie)

            for depense in resultats:
                print(depense)

        elif choix == "2":
            date_debut = input("Date de début (AAAA-MM-JJ) : ")
            date_fin = input("Date de fin (AAAA-MM-JJ) : ")
            resultats = filtrer_par_periode(
                depenses, date_debut, date_fin
            )

            for depense in resultats:
                print(depense)

        elif choix == "3":
            try:
                montant_min = float(input("Montant minimum : "))
                montant_max = float(input("Montant maximum : "))

                resultats = filtrer_par_montant(
                    depenses, montant_min, montant_max
                )

                for depense in resultats:
                    print(depense)

            except ValueError:
                print("Veuillez entrer des montants valides.")

        elif choix == "0":
            break

        else:
            print("Choix invalide.")
if __name__ == "__main__":
    main()