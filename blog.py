import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

AIDE = """Usage :
  python blog.py lire ID
  python blog.py creer "Titre" "Contenu"
  python blog.py modifier ID "Nouveau titre"
  python blog.py supprimer ID"""


def afficher(reponse):
    print("Code   :", reponse.status_code)
    print("Réponse:", reponse.json())


# sys.argv contient les mots tapés : ["blog.py", "lire", "5"]
args = sys.argv[1:]

if len(args) == 2 and args[0] == "lire":
    afficher(requests.get(f"{BASE_URL}/posts/{args[1]}"))

elif len(args) == 3 and args[0] == "creer":
    article = {"title": args[1], "body": args[2], "userId": 1}
    reponse = requests.post(f"{BASE_URL}/posts", json=article, headers=HEADERS)
    afficher(reponse)
    # Question 5 : vérifier l'en-tête envoyé
    print("En-tête envoyé :", reponse.request.headers["Content-Type"])

elif len(args) == 3 and args[0] == "modifier":
    reponse = requests.patch(f"{BASE_URL}/posts/{args[1]}",
                             json={"title": args[2]}, headers=HEADERS)
    afficher(reponse)
    print("En-tête envoyé :", reponse.request.headers["Content-Type"])

elif len(args) == 2 and args[0] == "supprimer":
    afficher(requests.delete(f"{BASE_URL}/posts/{args[1]}"))

else:
    print(AIDE)