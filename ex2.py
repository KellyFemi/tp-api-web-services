import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Questions 1 et 2 : tâches de l'utilisateur 5
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 5})
print("URL appelée :", reponse.url)

taches = reponse.json()
terminees = sum(1 for t in taches if t["completed"])
print("Terminées     :", terminees)
print("Non terminées :", len(taches) - terminees)


def pourcentage(liste):
    """Pourcentage de tâches terminées dans une liste."""
    return sum(1 for t in liste if t["completed"]) / len(liste) * 100


# Question 3a : une requête par utilisateur (10 appels)
print("\n--- Méthode A : 10 requêtes ---")
debut = time.time()
for user_id in range(1, 11):
    todos = requests.get(f"{BASE_URL}/todos", params={"userId": user_id}).json()
    print(f"Utilisateur {user_id} : {pourcentage(todos):.1f} %")
duree_a = time.time() - debut

# Question 3b : une seule requête, puis regroupement en Python
print("\n--- Méthode B : 1 requête ---")
debut = time.time()
todos = requests.get(f"{BASE_URL}/todos").json()

groupes = {}  # {userId: [tâches]}
for t in todos:
    groupes.setdefault(t["userId"], []).append(t)

for user_id, liste in groupes.items():
    print(f"Utilisateur {user_id} : {pourcentage(liste):.1f} %")
duree_b = time.time() - debut

# Question 4 : comparaison des temps
print(f"\nMéthode A : {duree_a:.2f} s")
print(f"Méthode B : {duree_b:.2f} s")
# La méthode A est plus lente car elle fait 10 allers-retours réseau.
# La méthode B n'en fait qu'un, et le regroupement en Python est quasi instantané.

# Question 5 : articles 11 à 20
print("\n--- Articles 11 à 20 ---")
articles = requests.get(f"{BASE_URL}/posts", params={"_page": 2, "_limit": 10}).json()
for a in articles:
    print(f"[{a['id']}] {a['title']}")