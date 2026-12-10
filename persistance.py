import json


def sauvegarder_donnees(utilisateur, depenses):
    donnees = {
        "utilisateur": utilisateur,
        "depenses": depenses
    }

    try:
        with open("donnees.json", "w", encoding="utf-8") as fichier:
            json.dump(donnees, fichier, indent=4, ensure_ascii=False)

        print("Données sauvegardées avec succès.")

    except OSError:
        print("Erreur : impossible de sauvegarder les données.")

def charger_donnees():
    try:
        with open("donnees.json", "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)

        utilisateur = donnees.get("utilisateur", {})
        depenses = donnees.get("depenses", [])

        return utilisateur, depenses

    except FileNotFoundError:
        print("Aucune sauvegarde trouvée.")
        return {}, []

    except (json.JSONDecodeError, OSError):
        print("Erreur lors du chargement des données.")
        return {}, []