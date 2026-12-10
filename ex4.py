import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

# Question 1 : créer (POST)
nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
print("POST :", reponse.status_code, "- id :", reponse.json()["id"])
# 201 (Created) et non 200 : une nouvelle ressource a été créée.

# Question 2 : PUT remplace tout, PATCH modifie une partie
put = requests.put(f"{BASE_URL}/posts/1", json={"title": "Titre PUT"}, headers=HEADERS)
print("\nPUT   :", put.json())

patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Titre PATCH"}, headers=HEADERS)
print("PATCH :", patch.json())
# Avec PUT, "body" et "userId" disparaissent. Avec PATCH, ils sont conservés.

# Question 3 : supprimer (DELETE)
suppr = requests.delete(f"{BASE_URL}/posts/1")
print("\nDELETE :", suppr.status_code, suppr.json())   