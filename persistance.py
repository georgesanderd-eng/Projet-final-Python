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

        if not isinstance(donnees, dict):
            raise ValueError("Format de sauvegarde invalide.")

        utilisateur = donnees.get("utilisateur", {})
        depenses = donnees.get("depenses", [])

        if not isinstance(utilisateur, dict):
            utilisateur = {}

        if not isinstance(depenses, list):
            depenses = []
        return utilisateur, depenses

    except FileNotFoundError:
        print("Aucune sauvegarde trouvée.")
        return {}, []

    except (json.JSONDecodeError, OSError):
        print("Erreur lors du chargement des données.")
        return {}, []
    except (json.JSONDecodeError, OSError, ValueError):
        print("Erreur lors du chargement des données.")
        return {}, []