# Phase 1: Python Foundations — Trainer Guide

**Session format:** 2 hrs Saturday live + 4 hrs self-study  
**File to run:** `python 03_foundations.py`  
**Domain:** MAZE Bank (keeps it real for the finance folks in the room)

---

## Setup before you start

Activate the virtual environment and run the file:

```
source .venv/bin/activate        # Mac / Linux
.venv\Scripts\activate           # Windows

python 03_foundations.py
```

You should see clean output for all 7 sections with no errors. If something
crashes, the section class tells you exactly which topic to look at.

---

## How to run from command prompt

```
(.venv) (base) somr@Soms-MacBook-Pro SteppingStone1Code % python
Python 3.11.4 (main, Jul  5 2023, 08:54:11) [Clang 14.0.6 ] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from foundations_03 import *
>>> VariablesAndTypes().run()

=======================================================
  SECTION 1 — Variables & Data Types
=======================================================

  Customer      : Priya Sharma
  Account No.   : 10042837
  Balance       : $12,430.75
  Credit Score  : 742
  Interest Rate : 7.25%
  Account Active: True

  --- type() check ---
  type(account_balance) = <class 'float'>
  type(customer_name)   = <class 'str'>
  type(is_active)       = <class 'bool'>
>>> 

```

---

## Section 1 — Variables & Data Types

**Opening line:** *"Every piece of data your AI agent touches starts here. A
credit score is an int. A customer name is a string. A frozen-account flag is a
boolean. Get these right and everything else falls into place."*

**Key points:**
- Python infers the type automatically — no `int x = 5` like Java/C#
- `f-strings` are the modern way to embed variables in text (Python 3.6+)
- `type()` is your first debugging move when something acts weird

**Live experiment — run this in the interpreter with the group:**
```python
>>> is_active = True
>>> print(is_active + 1)
```
Answer is `2`. Because `True == 1` in Python. Never fails to get a reaction.

---

## Section 2 — Control Flow

**Opening line:** *"This is the decision layer. Every loan approval, fraud flag,
and risk tier in your systems is ultimately a chain of if/elif/else. ML just
learns where to draw the threshold lines from data — instead of us hard-coding
them."*

**Key points:**
- Indentation IS the code structure in Python — not curly braces
- `and` / `or` / `not` for combining conditions
- Draw the decision tree on the whiteboard BEFORE showing the code

**Whiteboard exercise:** Sketch the MAZE Bank loan approval tree (score bands,
debt-to-income check, fraud flag). Then ask the group to map the branches to
`if / elif / else` before you reveal the code. Instant buy-in.

---

## Section 3 — Loops

**Opening line:** *"An agent's core pattern is: think → act → observe → repeat.
That is a while loop. Processing a list of customers or API results is a for
loop. You'll write these a hundred times."*

**Key concepts to drill:**

| Keyword | What it does |
|---------|-------------|
| `for item in list` | Walk every item once |
| `enumerate(list, start=1)` | Walk with index AND value |
| `while condition` | Keep going until condition is False |
| `break` | Exit the entire loop immediately |
| `continue` | Skip this round, go to the next one |

**Quick quiz — ask before running:**
```python
for i in [1, 2, 3, 4, 5]:
    if i == 3:
        continue
    print(i)
```
*What gets printed?* (1, 2, 4, 5 — three is skipped, not stopped)

---

## Section 4 — Data Structures

**Opening line:** *"When Claude responds to your agent, the message arrives as
a Python dictionary. When a payment API returns data, it's a dictionary.
This section is the most important one in the entire Phase 1."*

**Quick reference for the group to screenshot:**

| Structure | Ordered | Changeable | Duplicates | Best for |
|-----------|---------|------------|------------|---------|
| `list`    | Yes | Yes | Yes | Sequences, histories |
| `dict`    | Yes (3.7+) | Yes | Keys: no | JSON, records, API responses |
| `tuple`   | Yes | No  | Yes | Immutable records, config |
| `set`     | No  | Yes | No  | Unique values, fast lookups |

**The big moment:** Pull up a real (or mocked) Claude API response:
```json
{
  "role": "assistant",
  "content": "The account balance is Rs 12,430.75."
}
```
*"Python loads this as a dictionary. `response['content']` — that's all it is.
Everything we build in Phase 4 is dicts all the way down."*

**Self-study exercise:** Given this list, write code to extract only
transactions above Rs 500 into a new list:
```python
transactions = [250, 1200, 80, 750, 45, 980, 320]
```

---

## Section 5 — Functions

**Opening line:** *"Functions are reusable packages of logic. In Phase 4 we
hand functions to Claude as tools. The AI reads the docstring to understand
what the function does and when to call it. Write good docstrings from day one."*

**Key patterns:**

```python
# Basic
def greet(name):
    return f"Hello, {name}"

# Default parameter
def apply_rate(balance, rate=0.035):
    return balance * (1 + rate)

# Multiple return values
def stats(nums):
    return sum(nums), len(nums)      # returns a tuple
total, count = stats([10, 20, 30])  # unpack it
```

**Foreshadow for Phase 4:** Show `calculate_emi` and say:
*"In Week 6, we register this function as a Claude tool. The model reads
the docstring, decides when to call it, picks the arguments, and reports
back. You just wrote your first agent tool."*

---

## Section 6 — Error Handling

**Opening line:** *"Production code will hit bad data, network timeouts, and
user input that makes no sense. try/except is the seatbelt. You don't skip it
because you think you're a good driver."*

**The pattern to memorise:**
```python
try:
    result = risky_operation()
except SpecificError as e:
    handle_it_gracefully()
except Exception as e:
    fallback()
finally:
    always_runs_cleanup()   # logging, close DB, etc.
```

**Team discussion:** *"What should our MAZE Bank agent do when the payment
API returns a 500 error? Crash? Retry 3 times with back-off? Escalate to a
human? Write that decision out in plain English first — then map it to
try/except logic."*

---

## Section 7 — File I/O

**Opening line:** *"An agent that can't write anything down forgets everything
when the program stops. Files are the simplest form of persistent memory.
We'll upgrade to databases later, but the read/write pattern is identical."*

**The two patterns to tattoo on your brain:**

```python
# Write
with open("data.json", "w") as f:
    json.dump(my_dict, f, indent=4)

# Read
with open("data.json", "r") as f:
    my_dict = json.load(f)
```

**Always use `with open(...)`** — it closes the file automatically even if an
error occurs inside the block.

**Agent memory demo:** Show the group that you can:
1. Save a customer dict to `state.json` at end of run
2. Load it at the start of the next run
3. The agent "remembers" where it left off

*"That is persistent agent memory. We will build a real version of this in
Phase 4."*

---

## Self-Study Exercises (4 hrs)

Work through these before next Saturday. The stretch exercise is the one
that proves you actually got it.

1. **Variables:** Build a dict for your own imaginary MAZE Bank account
   — at least 6 fields including a list of 3 recent transactions.

2. **Control Flow:** Write an if/elif/else block that prints a risk tier
   based on credit score: Excellent (750+), Good (700–749), Fair (650–699),
   Poor (<650).

3. **Loops:** Given a list of 10 transaction amounts (positive and negative),
   write a loop that separately totals all credits and all debits.

4. **Functions:** Write `is_eligible_for_card(income, age, credit_score)`
   that returns `True` or `False` with your own eligibility rules.

5. **File I/O:** Save your account dict from Exercise 1 to a JSON file,
   read it back, and print every key-value pair using a loop.

6. **Stretch:** Combine everything. Create a `MazeAccount` class with
   methods: `deposit(amount)`, `withdraw(amount)`, `get_summary()`, and
   `save_to_file(path)`. `withdraw` should use try/except for
   insufficient funds. `save_to_file` should write JSON.

---

## What connects forward

Every topic in this file reappears in a more powerful form:

- Variables → Phase 2: typed dataclasses, Pydantic models
- Dicts → Phase 4: JSON tool calls, API request/response parsing
- Functions → Phase 4: registered as Claude agent tools
- File I/O → Phase 4: agent state persistence, RAG document loading
- Error handling → Phase 3/4: API retry logic, graceful agent degradation
