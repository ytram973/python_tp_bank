from datetime import date


class CompteBancaire:
    def __init__(self, numero, client_id, solde=0.0):
        self.numero = numero
        self.client_id = client_id
        self.solde = solde
        self.date_ouverture = str(date.today())
        self.operations = []

    def ajouter_operation(self, operation):
        self.operations.append(operation)

    def to_dict(self):
        return {
            "_id": int(self.numero),
            "client_id": int(self.client_id),
            "solde": self.solde,
            "date_ouverture": self.date_ouverture,
        }

    def __str__(self):
        return f"Compte({self.numero}, solde={self.solde}€)"