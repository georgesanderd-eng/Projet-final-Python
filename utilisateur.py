
def saisir_utilisateur(utilisateur):
    """Saisir les informations de l'utilisateur."""

    print("\n--- Saisie du profil ---")

    utilisateur["prenom"] = input("Prénom : ")
    utilisateur["nom"] = input("Nom : ")

    while True:
        try:
            age = int(input("Âge : "))

            if age > 0:
                utilisateur["age"] = age
                break

            print("L'âge doit être positif.")

        except ValueError:
            print("Veuillez entrer un nombre entier.")

    utilisateur["courriel"] = input("Courriel : ")

    print("Informations enregistrées.")
    return utilisateur


def afficher_utilisateur(utilisateur):
    """Afficher les informations de l'utilisateur."""

    print("\n--- PROFIL UTILISATEUR ---")

    if not utilisateur:
        print("Aucun profil enregistré.")
        return

    print("Prénom :", utilisateur["prenom"])
    print("Nom :", utilisateur["nom"])
    print("Âge :", utilisateur["age"])
    print("Courriel :", utilisateur["courriel"])


def modifier_utilisateur(utilisateur):
    """Modifier les informations de l'utilisateur."""

    if not utilisateur:
        print("Aucun profil à modifier.")
        return utilisateur

    print("\n--- MODIFICATION DU PROFIL ---")
    print("Laissez vide pour conserver l'ancienne valeur.")

    prenom = input("Nouveau prénom : ")
    nom = input("Nouveau nom : ")
    age = input("Nouvel âge : ")
    courriel = input("Nouveau courriel : ")

    if prenom:
        utilisateur["prenom"] = prenom

    if nom:
        utilisateur["nom"] = nom

    if age:
        try:
            nouvel_age = int(age)

            if nouvel_age > 0:
                utilisateur["age"] = nouvel_age
            else:
                print("Âge invalide.")

        except ValueError:
            print("Âge invalide.")

    if courriel:
        utilisateur["courriel"] = courriel

    print("Profil modifié avec succès.")

    return utilisateur

def afficher_utilisateur(utilisateur):
    print("\n--- PROFIL UTILISATEUR ---")

    if not utilisateur:
        print("Aucun profil enregistré.")
        return

    print("Prénom :", utilisateur["prenom"])
    print("Nom :", utilisateur["nom"])
    print("Âge :", utilisateur["age"])
    print("Courriel :", utilisateur["courriel"])


def modifier_utilisateur(utilisateur):
    if not utilisateur:
        print("Aucun profil à modifier.")
        return utilisateur

    print("\n--- MODIFICATION DU PROFIL ---")
    print("Laissez vide pour conserver l'ancienne valeur.")

    prenom = input("Nouveau prénom : ")
    nom = input("Nouveau nom : ")
    age = input("Nouvel âge : ")
    courriel = input("Nouveau courriel : ")

    if prenom:
        utilisateur["prenom"] = prenom

    if nom:
        utilisateur["nom"] = nom

    if age:
        try:
            nouvel_age = int(age)
            if nouvel_age > 0:
                utilisateur["age"] = nouvel_age
            else:
                print("Âge invalide.")
        except ValueError:
            print("Âge invalide.")

    if courriel:
        utilisateur["courriel"] = courriel

    print("Profil modifié avec succès.")

    return utilisateur

