import csv, json, os, requests
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("API_KEY")
with open("employees.csv") as f:
    employees = [{**f, "id": int(f["id"]), "salary": int(f["salary"])} for f in csv.DictReader(f)]
with open("employees.json", "w") as f:
    json.dump(employees, f, indent=2)
high_earners = [e for e in employees if e["salary"] > 50000]
with open("high_earners.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=employees[0].keys())
    w.writeheader()
    w.writerows(high_earners)
print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")
url = "https://jsonplaceholder" + ".typicode" + ".com/users"
try:
    users = requests.get(url, timeout=5).json()
    for u in users[:3]:
        print(f"{u["id"]} - {u["name"]} - {u["email"]}")
    parsed = [{"id": u.get("id"), "name": u.get("name"), "company": u.get("company", {}).get("name")} for u in users]
    with open("users.json", "w") as f:
        json.dump(parsed, f, indent=2)
    if requests.get(f"{url}/9999", timeout=5).status_code == 404:
        print("/users/9999 -> 404 Not Found")
except (requests.Timeout, requests.ConnectionError) as e:
    print(f"API Error: {e}")                



