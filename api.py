import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
nb_requetes = 0   # compteur de requêtes HTTP envoyées


def appel_api(route, tentatives=3):
    """Renvoie le JSON de la route, ou None en cas d'échec."""
    global nb_requetes
    for essai in range(tentatives + 1):
        try:
            nb_requetes += 1
            reponse = requests.get(f"{BASE_URL}{route}", timeout=2)
            reponse.raise_for_status()
            return reponse.json()
        except requests.exceptions.Timeout:
            print("Réponse trop lente.")
        except requests.exceptions.ConnectionError:
            print("Serveur injoignable.")
        except requests.exceptions.HTTPError as e:
            code = e.response.status_code
            print(f"Erreur HTTP {code}.")
            if code < 500:
                return None

        if essai < tentatives:
            time.sleep(2 ** essai)   # 1 s, 2 s, 4 s

    return None