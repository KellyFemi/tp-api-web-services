import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_user(user_id):
    """Renvoie le dictionnaire d'un utilisateur."""
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()

# Question 1 : code de retour et type renvoyé par .json()
reponse = requests.get(f"{BASE_URL}/users/1")
print(reponse.status_code)    # 200
print(type(reponse.json()))   

# Questions 2 et 3 : nom, e-mail et ville de l'utilisateur 1
user = get_user(1)
print(user["name"])
print(user["email"])
print(user["address"]["city"])  

# Question 4 : liste de tous les utilisateurs
users = requests.get(f"{BASE_URL}/users").json()  
for u in users:
    print(f"[{u['id']}] {u['name']} - {u['company']['name']}")