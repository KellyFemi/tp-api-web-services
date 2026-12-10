import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# Question 5 : réessayer avec une attente croissante
def appel_api(url, tentatives=3):
    """Renvoie le JSON, ou None en cas d'échec.
    1 essai, puis jusqu'à `tentatives` nouveaux essais (après 1 s, 2 s, 4 s)."""
    for essai in range(tentatives + 1):
        try:
            reponse = requests.get(url, timeout=2)   # Question 4
            reponse.raise_for_status()
            return reponse.json()
        # Timeout doit être avant ConnectionError
        except requests.exceptions.Timeout:
            print("Réponse trop lente.")
        except requests.exceptions.ConnectionError:
            print("Serveur injoignable.")
        except requests.exceptions.HTTPError as e:
            code = e.response.status_code
            if code < 500:   # 404, etc. : inutile de réessayer
                print(f"Erreur {code} : pas de nouvel essai.")
                return None
            print(f"Erreur serveur {code}.")

        if essai < tentatives:
            attente = 2 ** essai   # 1, 2, 4
            print(f"Nouvel essai dans {attente} s...")
            time.sleep(attente)

    print("Abandon.")
    return None


# Question 2
def get_user(user_id):
    """Renvoie l'utilisateur, ou None s'il est introuvable ou inaccessible."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
        reponse.raise_for_status()
        return reponse.json()
    except requests.exceptions.HTTPError as e:
        print(f"Utilisateur {user_id} : erreur {e.response.status_code}.")
    except requests.exceptions.Timeout:
        print("Réponse trop lente.")
    except requests.exceptions.ConnectionError:
        print("Serveur injoignable.")
    return None


print("--- Q1 : utilisateur inexistant ---")
try:
    r = requests.get(f"{BASE_URL}/users/999", timeout=2)
    print(r.status_code, r.json())   # 404 {}
except requests.exceptions.RequestException as e:
    print("Échec :", e)

print("\n--- Q2 : get_user ---")
print(get_user(999))

print("\n--- Q3 : panne réseau ---")
appel_api("https://jsonplaceholder.invalid")

print("\n--- Q4 : délai dépassé (forcé) ---")
try:
    requests.get(f"{BASE_URL}/users", timeout=0.001)
except requests.exceptions.Timeout:
    print("Timeout intercepté.")

print("\n--- Q5 : 404 puis erreur 500 ---")
appel_api(f"{BASE_URL}/users/999")
appel_api("https://httpbin.org/status/500")   # service de test externe

# Tableau récapitulatif - Exercice 5
#
# | Situation             | Exception ou code   | Réaction du script                         |
# |-----------------------|---------------------|--------------------------------------------|
# | Ressource introuvable | 404 (HTTPError)     | Message, renvoie None, pas de nouvel essai |
# | Serveur injoignable   | ConnectionError     | Réessaie après 1, 2, 4 s, puis abandonne   |
# | Réponse trop lente    | Timeout             | Réessaie après 1, 2, 4 s, puis abandonne   |
# | Erreur serveur        | 5xx (HTTPError)     | Réessaie après 1, 2, 4 s, puis abandonne   |