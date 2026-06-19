from client import Client
from compte_bancaire import CompteBancaire
from operation import Depot, Retrait, Virement
from database import *


def menu_clients():
    choix = input("\n1.Créer 2.Rechercher 3.Modifier 4.Supprimer 5.Lister\nChoix : ")

    if choix == "1":
        c = Client(int(input("ID : ")), input("Nom : "), input("Prénom : "), input("Email : "))
        sauvegarder_client(c)

    elif choix == "2":
        print(clients_col.find_one({"_id": int(input("ID : "))}))

    elif choix == "3":
        modifier_client(int(input("ID : ")), input("Nom : "), input("Prénom : "), input("Email : "))

    elif choix == "4":
        supprimer_client(int(input("ID : ")))

    elif choix == "5":
        for c in lire_clients(): print(c)


def menu_comptes():
    choix = input("\n1.Créer 2.Consulter 3.Modifier 4.Supprimer 5.Lister\nChoix : ")

    if choix == "1":
        c = CompteBancaire(int(input("Numéro : ")), int(input("ID client : ")), float(input("Solde : ")))
        sauvegarder_compte(c)

    elif choix == "2":
        print(comptes_col.find_one({"_id": int(input("Numéro : "))}))

    elif choix == "3":
        modifier_compte(int(input("Numéro : ")), float(input("Nouveau solde : ")))

    elif choix == "4":
        supprimer_compte(int(input("Numéro : ")))

    elif choix == "5":
        for c in lire_comptes(): print(c)


def menu_operations():
    choix = input("\n1.Dépôt 2.Retrait 3.Virement 4.Historique\nChoix : ")

    if choix == "1":
        data = comptes_col.find_one({"_id": int(input("Numéro compte : "))})
        if not data: print("Compte introuvable."); return
        compte = CompteBancaire(data["_id"], data["client_id"], data["solde"])
        op = Depot(int(input("ID op : ")), float(input("Montant : ")), compte=compte)
        op.executer()
        sauvegarder_compte(compte)
        sauvegarder_operation(op)

    elif choix == "2":
        data = comptes_col.find_one({"_id": int(input("Numéro compte : "))})
        if not data: print("Compte introuvable."); return
        compte = CompteBancaire(data["_id"], data["client_id"], data["solde"])
        op = Retrait(int(input("ID op : ")), float(input("Montant : ")), compte=compte)
        op.executer()
        sauvegarder_compte(compte)
        sauvegarder_operation(op)

    elif choix == "3":
        src = comptes_col.find_one({"_id": int(input("Compte source : "))})
        dst = comptes_col.find_one({"_id": int(input("Compte destinataire : "))})
        if not src or not dst:
            print("Compte introuvable.")
            return
        c_src = CompteBancaire(src["_id"], src["client_id"], src["solde"])
        c_dst = CompteBancaire(dst["_id"], dst["client_id"], dst["solde"])
        op = Virement(int(input("ID op : ")), float(input("Montant : ")), compte=c_src, compte_destinataire=c_dst)
        op.executer()
        sauvegarder_compte(c_src)
        sauvegarder_compte(c_dst)
        sauvegarder_operation(op)

    elif choix == "4":
        for op in lire_operations(): print(op)


while True:
    choix = input("\n=== MENU ===\n1.Clients 2.Comptes 3.Opérations 0.Quitter\nChoix : ")
    if   choix == "1": menu_clients()
    elif choix == "2": menu_comptes()
    elif choix == "3": menu_operations()
    elif choix == "0": break