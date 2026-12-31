# AI Ticket Triage Tool
 
A practice tool that reads a help desk ticket and suggests a category, a priority, a reason and one question to ask the user. It runs on a small AI model, Llama 3.2 3B, through Ollama.
 
**A person always makes the final decision.** My test shows why.
 
## Results
 
I improved the prompt on 10 practice tickets. Then I ran 20 separate test tickets once.
 
| | Practice tickets | Test tickets |
| --- | --- | --- |
| Category right | 8 of 10 | 10 of 20 |
| Priority right | 9 of 10 | 14 of 20 |
| Both right | 7 of 10 | 8 of 20 |
 
The tool did worse on tickets it hadn't been tuned for. This is why I kept the test tickets separate.
 
## What went wrong
 
- **It missed a possible security problem.** A desktop went out after someone visited a random site. I marked it security, Critical. The AI said hardware, Medium.
- **It rated some small problems too high.** It gave Medium to three tickets I marked Low.
- **It often mixed up categories.** For example, it called a projector problem and a printer problem network instead of hardware.
 
It did rate two of my three Critical tickets as Critical.
 
## How it works
 
1. `prompt.txt` gives the AI my categories, priority rules and answer format.
2. `triage.py` runs the practice tickets and compares the answers with my labels.
3. It marks a question NEEDS REVIEW if it mentions a password, credential or code, or if part of the answer is missing.
4. `evaluate.py` runs the test tickets and saves every answer to `test_results.json`.
 
## My priority rules
 
Use the first one that fits.
 
| Priority | When to use it |
| --- | --- |
| Critical | Someone's safety is at risk, or an account or company data may be compromised |
| High | Customers, a team or a deadline within hours depends on it |
| Medium | One person is stuck or slowed down, and nobody else is waiting |
| Low | A small annoyance or request, or there's an easy workaround |
 
## What I learned
 
- **Test on new tickets.** A good practice score didn't mean it would work as well on others.
- **A rule in the prompt is not a guarantee.** When I told the AI never to ask for passwords, it asked for them more in that run. I added a check in the code instead.
- **Check which answers changed, not only the score.** One prompt change fixed some tickets and broke another.
- **The AI can invent details.** One reason mentioned a meeting that wasn't in the ticket.
 
## Limits
 
- 20 tickets is a small test, and I wrote and labeled them myself.
- Some labels are open to debate. For example, trouble logging into a work website could be network or access. I set my labels before the test and didn't change them after.
- The review check only matches words, so it can miss a risky question.
 
## Try it
 
You need Python 3 and [Ollama](https://ollama.com).
 
```
ollama pull llama3.2:3b
ollama serve
```
 
In a second terminal:
 
```
python3 triage.py
python3 evaluate.py
```
 
## Use of AI
 
I wrote the test tickets, chose the labels and priority rules, ran the experiments and decided what to change. Claude helped me plan the project, guided me through the code, wrote `evaluate.py` and the part that reads the AI's answers, and drafted this README. All tickets are made up.
 