import requests

headers = {
    "User-Agent": "Mozilla/5.0"
}
url="https://catfact.ninja/fact"
fact_number = int(input("How many cat facts would you like to know?\n"))
print("\nHere are your cat facts:\n")

for i in range(fact_number):
    response = requests.get(url, headers=headers)
    data = response.json()
    print(data['fact'])
    
    
  
    


