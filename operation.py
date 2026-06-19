from datetime import date


class Operation:
    def __init__(self, id, montant, compte):
        self.id = id
        self.montant = montant
        self.compte = compte
        self.date = str(date.today())

    def executer(self):
        raise NotImplementedError

    def to_dict(self):
        raise NotImplementedError

    def __str__(self):
        return f"{self.__class__.__name__}(id={self.id}, montant={self.montant}€)"


class Depot(Operation):
    def executer(self):
        self.compte.solde += self.montant
        self.compte.ajouter_operation(self)

    def to_dict(self):
        return {"_id": self.id, "type": "depot", "montant": self.montant,
                "date": self.date, "compte_numero": self.compte.numero}


class Retrait(Operation):
    def executer(self):
        self.compte.solde -= self.montant
        self.compte.ajouter_operation(self)

    def to_dict(self):
        return {"_id": self.id, "type": "retrait", "montant": self.montant,
                "date": self.date, "compte_numero": self.compte.numero}


class Virement(Operation):
    def __init__(self, id, montant, compte, compte_destinataire):
        super().__init__(id, montant, compte)
        self.compte_destinataire = compte_destinataire

    def executer(self):
        self.compte.solde -= self.montant
        self.compte_destinataire.solde += self.montant
        self.compte.ajouter_operation(self)
        self.compte_destinataire.ajouter_operation(self)

    def to_dict(self):
        return {"_id": self.id, "type": "virement", "montant": self.montant,
                "date": self.date, "compte_source": self.compte.numero,
                "compte_destinataire": self.compte_destinataire.numero}