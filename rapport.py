import argparse
import csv
import json
import sys

import api

# Options facultatives : --user 3 et --format csv json
parser = argparse.ArgumentParser(description="Rapport d'activité")
parser.add_argument("--user", type=int, help="identifiant d'un utilisateur")
parser.add_argument("--format", choices=["csv", "json"], help="format d'export")
args = parser.parse_args()

# Une seule requête par route (5 au total)
donnees = {}
for nom in ["users", "posts", "comments", "todos", "albums"]:
    donnees[nom] = api.appel_api(f"/{nom}")
    if donnees[nom] is None:
        sys.exit("API injoignable : rapport non généré.")

# Calculs pour chaque utilisateur
lignes = []
for u in donnees["users"]:
    ids_posts = {p["id"] for p in donnees["posts"] if p["userId"] == u["id"]}
    commentaires = [c for c in donnees["comments"] if c["postId"] in ids_posts]
    taches = [t for t in donnees["todos"] if t["userId"] == u["id"]]
    albums = [a for a in donnees["albums"] if a["userId"] == u["id"]]
    terminees = sum(1 for t in taches if t["completed"])

    lignes.append({
        "id": u["id"],
        "nom": u["name"],
        "ville": u["address"]["city"],
        "articles": len(ids_posts),
        "commentaires_recus": len(commentaires),
        "taches": len(taches),
        "taux_termine": round(terminees / len(taches) * 100, 1) if taches else 0.0,
        "albums": len(albums),
    })

if args.user is not None:
    lignes = [l for l in lignes if l["id"] == args.user]
if not lignes:
    sys.exit("Aucun utilisateur trouvé.")

# Tri par commentaires reçus, ordredécroissant
lignes.sort(key=lambda l: l["commentaires_recus"], reverse=True)

# Exports
if args.format in (None, "csv"):
    with open("rapport.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
        writer.writeheader()
        writer.writerows(lignes)

if args.format in (None, "json"):
    with open("rapport.json", "w", encoding="utf-8") as f:
        json.dump(lignes, f, indent=4, ensure_ascii=False)


# Résumé. "Plus actif" = le plus d'articles + de tâches terminées
def activite(l):
    return l["articles"] + l["taches"] * l["taux_termine"] / 100


plus_actif = max(lignes, key=activite)
moyenne = sum(l["taux_termine"] for l in lignes) / len(lignes)

print(f"Utilisateur le plus actif : {plus_actif['nom']}")
print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
print(f"Requêtes HTTP envoyées : {api.nb_requetes}")