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

category_score = 0
priority_score = 0

for ticket in tickets:
    full_prompt = rules + "\n\nTicket: " + ticket["text"]
    answer = ask_ai(full_prompt)
    lines = answer.splitlines()
    ai_category = lines[0].split(":")[1].strip().lower()
    ai_priority = lines[1].split(":")[1].strip().lower()
    print(ticket["id"], ai_category, ai_priority)
    question = lines[3]
    print(" ", question)
    if  "password" in question.lower() or "credential" in question.lower():
        print("  NEEDS REVIEW: may ask for private information")
    if ai_category == ticket["category"].lower():
        category_score = category_score + 1
    if ai_priority == ticket["priority"].lower():
        priority_score = priority_score + 1
    if ai_category != ticket["category"].lower():
        print("  Wrong category. AI:", ai_category, "| Mine:", ticket["category"])
    if ai_priority != ticket["priority"].lower():
        print("  Wrong priority. AI:", ai_priority, "| Mine:", ticket["priority"])
print("Category:", category_score, "of", len(tickets))
print("Priority:", priority_score, "of", len(tickets))
