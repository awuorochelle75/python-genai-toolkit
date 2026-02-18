import requests

response = requests.get("https://api.agify.io/?name=michael")
if response.status_code == 200:
    data = response.json()
    print(f"Predicted age for Michael: {data['age']}")
else:
    print("Error fetching API data")