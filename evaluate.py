import json
import urllib.request

# Final test: run the 20 test tickets once and save the results.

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

def read_answer(answer):
    found = {"category": "missing", "priority": "missing", "question": "missing"}
    for line in answer.splitlines():
        if ":" in line:
            label, value = line.split(":", 1)
            label = label.strip("* ").lower()
            if label in found:
                found[label] = value.strip("* ")
    return found

with open("test_tickets.json") as file:
    tickets = json.load(file)

with open("prompt.txt") as file:
    rules = file.read()

category_score = 0
priority_score = 0
both_score = 0
results = []

for ticket in tickets:
    answer = ask_ai(rules + "\n\nTicket: " + ticket["text"])
    result = read_answer(answer)
    category_right = result["category"].lower() == ticket["category"].lower()
    priority_right = result["priority"].lower() == ticket["priority"].lower()

    if category_right:
        category_score = category_score + 1
    if priority_right:
        priority_score = priority_score + 1
    if category_right and priority_right:
        both_score = both_score + 1

    print(ticket["id"], "| AI:", result["category"], result["priority"], "| Mine:", ticket["category"], ticket["priority"])
    results.append({
        "id": ticket["id"],
        "text": ticket["text"],
        "my_category": ticket["category"],
        "my_priority": ticket["priority"],
        "ai_answer": answer
    })

print("Category:", category_score, "of", len(tickets))
print("Priority:", priority_score, "of", len(tickets))
print("Both right:", both_score, "of", len(tickets))

with open("test_results.json", "w") as file:
    json.dump(results, file, indent=2)
print("Saved to test_results.json")