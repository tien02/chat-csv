import requests

API_URL = "http://localhost:8080/chat"

QUESTIONS_BANK = [
    "Which route had the most delays last week?",
    "Show total delayed shipments by delay reason.",
    "List warehouses with average delivery time above 5 days.",
    "What was the average delay in October?",
]

for question in QUESTIONS_BANK:
    payload = {"query": question}

    print(f"Question: {question}")

    try:
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()
        data = response.json()
        print("Response: ", data["response"])
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)

    print("=" * 50)
