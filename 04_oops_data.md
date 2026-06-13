# Phase 2: Intermediate Python — Trainer Guide

**Session format:** 2 hrs Saturday live + 4 hrs self-study  
**File to run:** `python oops_data_04.py`  
**Domain:** MAZE Bank — same world, more powerful tools

---

## Setup before you start

Add the new packages to `requirements.txt` (add these lines):
```
numpy
pandas
requests
```

Then install:
```
pip install -r requirements.txt
```

Run the file:
```
python oops_data_04.py
```

---

## How to run from the interpreter

```
(.venv) (base) somr@Soms-MacBook-Pro SteppingStone1Code % python
Python 3.11.4 (main, Jul  5 2023, 08:54:11) [Clang 14.0.6] on darwin
>>> from oops_data_04 import *
>>> OOPLesson().run()
>>> NumpyLesson().run()
>>> PandasLesson().run()
```

Each section class runs independently — great for focusing on one
topic at a time during Saturday's session.

---

## Section 1 — OOP Deep Dive

**Opening line:** *"In Phase 1 we put our lesson code in classes. Today we build
a class the way it's done in production — with proper encapsulation, controlled
access to data, inheritance, and a clean interface."*

**The three pillars — write these on the board:**

| Pillar | What it means | Example |
|--------|--------------|---------|
| Encapsulation | Data and behaviour live together | `_balance` + `deposit()` in `MazeAccount` |
| Inheritance | Child gets parent's methods free | `PremiumAccount(MazeAccount)` |
| Polymorphism | Same name, different behaviour | `overdraft_withdraw()` vs `withdraw()` |

**Key syntax to point at explicitly:**
- `self._balance` — the underscore is a convention: "don't touch this from outside"
- `@property` — makes `acc.balance` readable but not writable
- `super().__init__()` — calls the parent constructor; never skip this
- `__str__` — called automatically by `print(acc)`; always write one

**Live demo:** Show `isinstance(vip, MazeAccount)` returning `True`. Then say:
*"PremiumAccount IS a MazeAccount — same way every real banking system has
Account → SavingsAccount / CurrentAccount. In Phase 4, every agent class
inherits from a BaseAgent the same way."*

**Common mistake to flag:** forgetting `self` as the first parameter. Python
passes the instance automatically, but if you forget `self` in the definition,
you'll get a confusing `TypeError`. Point it out early.

---

## Section 2 — Advanced Python

**Opening line:** *"One more tool before we touch data: the Python idioms
you'll see in every production codebase. Comprehensions, lambdas, decorators."*

**The comprehension upgrade:**
```python
# Phase 1 style (works, but verbose):
credits = []
for t in transactions:
    if t > 0:
        credits.append(t)

# Phase 2 style (one line, same result):
credits = [t for t in transactions if t > 0]
```

Tell the team: use comprehensions when the logic fits on one readable line.
If it needs two conditions and a nested loop, use the for loop — readability wins.

**Lambda rule of thumb:** if you're naming it, use `def`. Lambda is for
anonymous functions you'll only use once (inside `sorted()`, `map()`, `filter()`).

**Decorator reveal:** Point back at `@property` and `@classmethod` from Section 1.
*"You already used decorators. The `@timer` decorator we just wrote works
exactly the same way — it wraps a function to add behaviour around it.
In Phase 3, `@pytest.mark` is a decorator. In Phase 4, Claude's tool
registration uses a decorator pattern too."*

---

## Section 3 — Modules & APIs

**Opening line:** *"Every AI agent talks to the outside world. Claude needs to
call APIs to fetch data, post results, trigger actions. The `requests` library
is how Python does HTTP."*

**The class wrapper pattern — this is the key teaching:**
```python
client = ApiClient()
user   = client.get("/users/1")       # clean
result = client.post("/posts", data)  # clean
```
vs.
```python
response = requests.get("https://jsonplaceholder.typicode.com/users/1",
                        headers={"Content-Type": "application/json"},
                        timeout=5)   # messy, repeated everywhere
```

*"Always wrap your API calls in a class. The messy HTTP details stay in one
place. Your agent code stays clean. And when the API changes its base URL,
you fix it in one line."*

**Self-study exercise:** Extend `ApiClient` with a `get_all_users()` method
that fetches `/users`, filters to users whose email ends in `.biz`,
and returns their names in a list.

---

## Section 4 — numpy

**Opening line:** *"numpy is the maths engine under scikit-learn, PyTorch,
and TensorFlow. You don't need to master it — you need to be comfortable
enough that arrays don't scare you when Phase 4 starts."*

**The core insight — vectorised operations:**
```python
# Python list (needs a loop):
balances = [12430, 11980, 13200]
with_interest = [b * 1.05 for b in balances]

# numpy array (no loop, 100x faster at scale):
balances = np.array([12430, 11980, 13200])
with_interest = balances * 1.05
```

**The feature matrix moment:**
Hold up the `shape (4, 3)` output and say:
*"In ML, this is called X — the feature matrix. 4 samples, 3 features.
Every scikit-learn model you train in Phase 4 expects exactly this shape.
When you call `model.fit(X, y)`, X is a numpy array that looks exactly like
`feature_matrix` above."*

**Self-study exercise:** Given the 7-day balance array, write numpy code to:
- Find all days where the balance was above the weekly median
- Calculate the percentage change from day 1 to day 7

---

## Section 5 — pandas

**Opening line:** *"Before you can train a model, you need clean data. Before
you have clean data, you need pandas. This is the most used library in all of
data science and ML engineering."*

**Key vocabulary to establish:**
- **DataFrame** = the full table (all rows and columns)
- **Series** = one column (`df["balance"]` → Series)
- **Index** = the row label (default is 0, 1, 2... but can be anything)

**The workflow every data engineer follows — write it on the board:**
```
Load → Explore → Filter → Transform → Aggregate → Handle nulls → Export
```

The code in Section 5 does all seven steps on the MAZE Bank dataset.

**GroupBy is the power move:** Show the output and say:
*"We just answered 'what's the average balance by account type?' in 6 lines.
That's a SQL GROUP BY — but in Python, on data that came from anywhere:
a CSV, a database, an API, a pandas read_excel."*

**The fillna moment:**
*"Every real dataset has missing values. `isnull().sum()` shows you where.
`fillna()` fixes it. In ML, a single NaN in one row causes the entire
`model.fit()` to crash. You will use fillna before EVERY model train."*

**Self-study exercise:** Using the MAZE Bank DataFrame:
1. Add a column `"days_since_last_txn"` with random values 1–30
   (use `np.random.randint(1, 31, size=len(df))`)
2. GroupBy `risk_tier` and find the average `days_since_last_txn` per tier
3. Filter to only customers who haven't transacted in 20+ days

---

## Section 6 — async / await

**Opening line:** *"Normal Python is synchronous — it waits. Async Python
fires and forgets until the result is ready. For agents that need to talk
to multiple services in one turn, this is the difference between 750ms
and 250ms response time."*

**The mental model to draw:**
```
Sync:   [fetch_balance]──────►[fetch_score]──────►[done]   ~750ms
Async:  [fetch_balance]──────►
        [fetch_score]─────────►[done]                       ~250ms
                                      ^ all finish here
```

**Key words — put these on the board:**

| Keyword | Role |
|---------|------|
| `async def` | "This function can be paused mid-run" |
| `await` | "Pause here until this coroutine finishes" |
| `asyncio.gather()` | "Start all of these at once" |
| `asyncio.run()` | "Entry point — run the async world from sync code" |

**The speedup demo:** The output should show ~3x speedup for 3 parallel calls.
*"In Phase 4, your agent will call Claude, read from a database, and post to
Slack — all in one `gather()`. You get all three results in the time of the
slowest one. That is the agentic pattern."*

**Common mistake:** calling an `async def` function without `await` — you get
a coroutine object back, not the result. Show this in the interpreter:
```python
>>> result = asyncio.sleep(1)   # no await — returns a coroutine object!
>>> print(result)               # <coroutine object sleep at 0x...>
```

---

## Self-Study Exercises (4 hrs)

1. **OOP:** Add a `to_dict()` method to `MazeAccount` that returns the account
   as a dictionary. Then add a `save(path)` method that writes that dict to
   a JSON file (revisit Phase 1 File I/O).

2. **Comprehensions:** Given a list of 20 random transaction amounts, use a
   single dict comprehension to build `{"credits": [...], "debits": [...]}`.

3. **Requests:** Use `ApiClient` to fetch all posts from `/posts` and find
   the `userId` that posted the most. (Hint: `collections.Counter`)

4. **numpy:** Create a 5x4 feature matrix of random integers representing
   balance (0–100k), credit score (300–900), age (18–65), txn count (0–200).
   Calculate the mean and standard deviation of each column.

5. **pandas:** Load the MAZE Bank DataFrame, add a `"loyalty_years"` column
   with random values 1–10, then find the top 2 most loyal customers per
   `account_type` ranked by `loyalty_years`.

6. **Stretch:** Build a `MazeBankDashboard` class that:
   - Holds a pandas DataFrame of customers
   - Has `top_customers(n)` returning the n highest-balance accounts as a list of dicts
   - Has `risk_summary()` returning a GroupBy summary by `risk_tier`
   - Has `save_report(path)` writing the risk summary to a JSON file
   - Wraps the above in an `async def generate()` that could call two data
     sources in parallel using `asyncio.gather()`

---

## What connects forward

| Phase 2 topic | Where it reappears |
|--------------|-------------------|
| OOP / classes | Phase 4: `Agent`, `Tool`, `Memory` classes |
| Decorators | Phase 3: `@pytest.mark`, Phase 4: tool registration |
| `requests` | Phase 4: wrapping Claude API calls |
| numpy arrays | Phase 4: feature matrices for scikit-learn, PyTorch tensors |
| pandas DataFrames | Phase 4: data ingestion before model training |
| async / gather | Phase 4: parallel tool calls in the agent loop |
