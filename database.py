from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"
DB_NAME   = "banque_db"

client = MongoClient(MONGO_URI)
db     = client[DB_NAME]

clients_col    = db["clients"]
comptes_col    = db["comptes"]
operations_col = db["operations"]


# client requete

def sauvegarder_client(client_obj):
    data = client_obj.to_dict()
    data.pop("_id")
    clients_col.update_one({"_id": int(client_obj.id)}, {"$set": data}, upsert=True)

def lire_clients():
    return list(clients_col.find())

def modifier_client(id, nom, prenom, email):
    clients_col.update_one({"_id": int(id)}, {"$set": {"nom": nom, "prenom": prenom, "email": email}})

def supprimer_client(id):
    clients_col.delete_one({"_id": int(id)})


# compte requete

def sauvegarder_compte(compte_obj):
    data = compte_obj.to_dict()
    data.pop("_id")
    comptes_col.update_one({"_id": int(compte_obj.numero)}, {"$set": data}, upsert=True)

def lire_comptes():
    return list(comptes_col.find())

def modifier_compte(numero, solde):
    comptes_col.update_one({"_id": int(numero)}, {"$set": {"solde": solde}})

def supprimer_compte(numero):
    comptes_col.delete_one({"_id": int(numero)})


# operation requete

def sauvegarder_operation(operation_obj):
    data = operation_obj.to_dict()
    data.pop("_id")
    operations_col.update_one({"_id": int(operation_obj.id)}, {"$set": data}, upsert=True)

def lire_operations():
    return list(operations_col.find())