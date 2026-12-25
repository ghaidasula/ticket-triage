import json
import urllib.request

def ask_ai(prompt):
    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0}
    }
    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request) as response:
        return json.load(response)["response"]
    
with open("practice_tickets.json") as file:
    tickets = json.load(file)

with open("prompt.txt") as file:
    rules = file.read()

for ticket in tickets:
    full_prompt = rules + "\n\nTicket: " + ticket["text"]
    answer = ask_ai(full_prompt)
    print(ticket["id"], answer)
