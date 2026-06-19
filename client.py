class Client:
    def __init__(self, id, nom, prenom, email):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.comptes = []

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def to_dict(self):
        return {
            "_id": int(self.id),
            "nom": self.nom,
            "prenom": self.prenom,
            "email": self.email,
        }

    def __str__(self):
        return f"Client({self.prenom} {self.nom})"