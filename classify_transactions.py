import requests
import random
from datetime import datetime, timedelta

# Configuration de l'API n8n
N8N_WEBHOOK_URL = "http://localhost:5678/webhook-test/add_data"  # Remplacez par l'URL de votre webhook n8n

# Fonction pour générer des données de transactions
def generate_transactions(n=5):
    transactions = []
    base_date = datetime(2025, 12, 1)  # Date de départ

    for i in range(n):
        # Génère un montant aléatoire entre 5.00 et 200.00
        montant = round(random.uniform(5.00, 50.00), 2)
        # Génère une date incrémentée chaque jour
        date = (base_date + timedelta(days=i)).strftime('%Y-%m-%dT%H:%M:00')
        transactions.append((montant, f"{date}"))
    return transactions

# Génère les transactions
transactions = generate_transactions(10)  # 10 transactions

# Prépare les données pour n8n
data = {
    "transactions": [
        {"montant": montant, "date": date}
        for montant, date in transactions
    ]
}

# Envoie les données à n8n
response = requests.post(
    N8N_WEBHOOK_URL,
    json=data,
    headers={"Content-Type": "application/json"}
)

# Affiche la réponse de n8n
print("Réponse de n8n:", response.status_code, response.text)
