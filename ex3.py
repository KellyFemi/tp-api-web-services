import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Nombre de requêtes HTTP envoyées par ce script : 3
# (une par route : /users, /posts, /comments)
users = requests.get(f"{BASE_URL}/users").json()
posts = requests.get(f"{BASE_URL}/posts").json()
comments = requests.get(f"{BASE_URL}/comments").json()

# Index pour relier les données (comme une jointure)
users_par_id = {u["id"]: u for u in users}
posts_par_id = {p["id"]: p for p in posts}

commentaires_par_post = {}  # {postId: [commentaires]}
for c in comments:
    commentaires_par_post.setdefault(c["postId"], []).append(c)


# Question 1
def afficher_article(post_id):
    """Affiche le titre, l'auteur et le nombre de commentaires d'un article."""
    post = posts_par_id[post_id]
    auteur = users_par_id[post["userId"]]
    nb = len(commentaires_par_post.get(post_id, []))
    print(f"Titre   : {post['title']}")
    print(f"Auteur  : {auteur['name']}")
    print(f"Comment.: {nb}")


afficher_article(1)

# Question 2 : utilisateur ayant reçu le plus de commentaires
totaux = {}  # {userId: nombre de commentaires reçus}
for p in posts:
    nb = len(commentaires_par_post.get(p["id"], []))
    totaux[p["userId"]] = totaux.get(p["userId"], 0) + nb

meilleur_id = max(totaux, key=totaux.get)
print(f"\nLe plus commenté : {users_par_id[meilleur_id]['name']} "
      f"({totaux[meilleur_id]} commentaires)")

# En cas d'égalité, max() garde le premier rencontré.

# Question 3 : domaines des e-mails des commentateurs de l'utilisateur 1
domaines = set()  #  set pour supprime les doublons
for p in posts:
    if p["userId"] == 1:
        for c in commentaires_par_post.get(p["id"], []):
            domaines.add(c["email"].split("@")[1])

print("\nDomaines :")
for d in sorted(domaines):
    print("-", d)