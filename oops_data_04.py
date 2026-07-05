# ============================================================
#  oops_data_04.py
#  Weekend Warriors — Phase 2: Intermediate Python
#
#  Phase 1 gave you the building blocks. Phase 2 is where
#  you start writing code that looks like real production
#  work. Every pattern here appears in a real AI system.
#
#  Covers:
#    1. OOP Deep Dive     (classes, inheritance, properties)
#    2. Advanced Python   (comprehensions, lambdas, decorators)
#    3. Modules & APIs    (pip, requests, wrapping external calls)
#    4. numpy             (arrays, vectorised math, statistics)
#    5. pandas            (DataFrames — the core of ML data prep)
#    6. async / await     (parallel calls for agent workflows)
#
#  Before running, update requirements.txt and run:
#    pip install numpy pandas requests
#
#  Run it:  python oops_data_04.py
# ============================================================

import asyncio
import json
import time

try:
    import numpy as np
    NUMPY_OK = True
except ImportError:
    NUMPY_OK = False
    print("  [!] numpy not found. Run: pip install numpy")

try:
    import pandas as pd
    PANDAS_OK = True
except ImportError:
    PANDAS_OK = False
    print("  [!] pandas not found. Run: pip install pandas")

try:
    import requests
    REQUESTS_OK = True
except ImportError:
    REQUESTS_OK = False
    print("  [!] requests not found. Run: pip install requests")


# ============================================================
# SECTION 1 — OOP Deep Dive
# ============================================================
# In Phase 1 we used classes to organise our lesson runner.
# Now we're going to model a real domain object the RIGHT way.
#
# The three pillars every interviewer will ask about:
#   Encapsulation  — data + behaviour live together in the class
#   Inheritance    — child classes extend parents, get their methods
#   Polymorphism   — same method name, different behaviour per class

class MazeAccount:
    """
    Models a MAZE Bank current/savings account.
    Demonstrates: __init__, @property, method chaining,
                  @classmethod, @staticmethod, __str__
    """

    # Class variable — shared by ALL MazeAccount instances
    bank_name     = "MAZE Bank"
    interest_rate = 0.035           # 3.5% default

    def __init__(self, owner, account_no, opening_balance=0.0):
        # Instance variables — unique to EACH object
        self.owner      = owner
        self.account_no = account_no
        self._balance   = opening_balance   # underscore = "treat as private"
        self._history   = []                # list of (description, amount) tuples

    # @property makes _balance readable as acc.balance (no brackets)
    # but prevents direct assignment — acc.balance = 999 will fail
    @property
    def balance(self):
        return self._balance

    def deposit(self, amount, description="Deposit"):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._history.append((description, +amount))
        return self     # returning self enables method chaining

    def withdraw(self, amount, description="Withdrawal"):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise Exception(f"Insufficient funds: have Rs {self._balance:,.2f}")
        self._balance -= amount
        self._history.append((description, -amount))
        return self

    def print_statement(self):
        print(f"\n    {self.bank_name} — Statement: {self.owner}")
        print(f"    {'Description':<28} {'Amount':>10}")
        print(f"    {'-'*40}")
        for desc, amt in self._history:
            print(f"    {desc:<28} {amt:>+10.2f}")
        print(f"    {'-'*40}")
        print(f"    {'Closing balance':<28} {self._balance:>10.2f}")

    @classmethod
    def from_dict(cls, data):
        """
        Alternative constructor — build an account from a JSON/dict payload.
        @classmethod gets the class (cls) not the instance (self).
        Useful when loading records from a database or API response.
        """
        return cls(data["owner"], data["account_no"], data.get("balance", 0.0))

    @staticmethod
    def validate_account_no(account_no):
        """
        @staticmethod has no access to self or cls.
        Use it for utility functions that logically belong to the class
        but don't need any instance or class state.
        """
        return isinstance(account_no, int) and len(str(account_no)) == 8

    def __str__(self):
        """Called when you print(account) — make it human-readable."""
        return f"MazeAccount({self.owner}, #{self.account_no}, Rs {self._balance:,.2f})"

    def __repr__(self):
        """Called in the interpreter — more technical, for debugging."""
        return (f"MazeAccount(owner={self.owner!r}, "
                f"account_no={self.account_no}, balance={self._balance})")


class PremiumAccount(MazeAccount):
    """
    INHERITANCE: PremiumAccount extends MazeAccount.
    It gets every method from the parent for free, plus its own extras.
    """

    interest_rate = 0.055   # overrides the parent's class variable

    def __init__(self, owner, account_no, opening_balance=0.0, credit_limit=100000):
        super().__init__(owner, account_no, opening_balance)  # call parent __init__
        self.credit_limit = credit_limit
        self.tier         = "Premium"

    def overdraft_withdraw(self, amount, description="Overdraft"):
        """
        POLYMORPHISM: same concept as withdraw() but different rules.
        Premium customers can draw against their credit limit.
        """
        available = self._balance + self.credit_limit
        if amount > available:
            raise Exception(f"Exceeds combined limit of Rs {available:,.2f}")
        self._balance -= amount
        self._history.append((description, -amount))
        return self

    def __str__(self):
        return (f"PremiumAccount({self.owner}, #{self.account_no}, "
                f"Rs {self._balance:,.2f}, limit=Rs {self.credit_limit:,})")


class OOPLesson:
    """Phase 2, Topic 1: OOP Deep Dive"""

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 1 — OOP Deep Dive")
        print("=" * 55)

        # --- Instantiation ---
        print("\n  --- Creating instances ---")
        acc = MazeAccount("Priya Sharma", 10042837, 5000.00)
        print(f"  {acc}")

        # --- Method chaining (each method returns self) ---
        print("\n  --- Method chaining + statement ---")
        acc.deposit(1200.00, "Salary credit") \
           .withdraw(980.00,  "Rent") \
           .withdraw(45.50,   "Swiggy order") \
           .deposit(200.00,   "Freelance payment")
        acc.print_statement()

        # --- @property in action ---
        print(f"\n  --- @property ---")
        print(f"  acc.balance = {acc.balance}")
        # acc.balance = 9999  # <- would raise AttributeError — try it!

        # --- @classmethod: build from a dict payload ---
        print(f"\n  --- @classmethod: from_dict ---")
        payload = {"owner": "Ravi Kumar", "account_no": 20019834, "balance": 8500.0}
        acc2 = MazeAccount.from_dict(payload)
        print(f"  Built from dict: {acc2}")

        # --- @staticmethod: validation utility ---
        print(f"\n  --- @staticmethod: validate_account_no ---")
        for no in [10042837, 1234, "abc"]:
            print(f"  {str(no):<12} valid? {MazeAccount.validate_account_no(no)}")

        # --- Inheritance + polymorphism ---
        print(f"\n  --- Inheritance: PremiumAccount ---")
        vip = PremiumAccount("Neha Joshi", 99001234, 2000.00, credit_limit=50000)
        print(f"  {vip}")
        print(f"  Interest rate (overridden): {vip.interest_rate * 100:.1f}%")

        vip.overdraft_withdraw(10000.00, "Emergency loan draw")
        print(f"  Balance after overdraft: Rs {vip.balance:,.2f}")

        # isinstance() checks the full inheritance chain
        print(f"\n  isinstance(vip, MazeAccount)   = {isinstance(vip, MazeAccount)}")
        print(f"  isinstance(vip, PremiumAccount) = {isinstance(vip, PremiumAccount)}")
        print(f"  isinstance(acc, PremiumAccount) = {isinstance(acc, PremiumAccount)}")

        # TRAINER: The isinstance() output is the insight.
        # PremiumAccount IS a MazeAccount — same way a SavingsAccount
        # IS an Account in every real banking system.
        # In Phase 4 every Agent class will inherit from a BaseAgent.


# ============================================================
# SECTION 2 — Advanced Python
# ============================================================
# These are the tools that separate "I took a Python tutorial"
# from "I write Python every day." Short, expressive, powerful.

class AdvancedPythonLesson:
    """Phase 2, Topic 2: Comprehensions, lambdas, decorators"""

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 2 — Advanced Python")
        print("=" * 55)

        transactions = [250, -45, 1200, -980, 75, -200, 5000, -1500]
        customers = [
            {"name": "Priya",  "score": 742, "balance": 12430},
            {"name": "Ravi",   "score": 601, "balance": 3200},
            {"name": "Ananya", "score": 810, "balance": 54000},
            {"name": "Kiran",  "score": 558, "balance": 1100},
        ]

        # --- List comprehension ---
        # Pattern: [expression for item in iterable if condition]
        # Replaces a 3-line for-loop with one readable line.
        credits = [t for t in transactions if t > 0]
        debits  = [t for t in transactions if t < 0]
        scaled  = [round(t * 1.05, 2) for t in credits]  # apply 5% uplift

        print(f"\n  --- List Comprehensions ---")
        print(f"  All         : {transactions}")
        print(f"  Credits     : {credits}")
        print(f"  Debits      : {debits}")
        print(f"  Credits +5%: {scaled}")

        # --- Dict comprehension ---
        # Build a quick name → score lookup in one line
        score_lookup = {c["name"]: c["score"] for c in customers}
        print(f"\n  --- Dict Comprehension ---")
        print(f"  Score lookup: {score_lookup}")

        # Conditional dict comprehension — only "good" customers
        good_scores = {name: score for name, score in score_lookup.items()
                       if score >= 700}
        print(f"  Score >= 700: {good_scores}")

        # --- Lambda functions ---
        # An anonymous (nameless) function for one-off short logic.
        # Syntax: lambda arguments: expression
        # Use when you'd write a tiny named function just to throw it away.

        by_score   = sorted(customers, key=lambda c: c["score"], reverse=True)
        by_balance = sorted(customers, key=lambda c: c["balance"])

        print(f"\n  --- Lambda: sorting ---")
        print(f"  Highest score first : {[c['name'] for c in by_score]}")
        print(f"  Lowest balance first: {[c['name'] for c in by_balance]}")

        # --- map() and filter() ---
        # map()    — transform every item
        # filter() — keep only items that pass a test
        balances      = [c["balance"] for c in customers]
        with_interest = list(map(lambda b: round(b * 1.05, 2), balances))
        high_value    = list(filter(lambda c: c["balance"] > 5000, customers))

        print(f"\n  --- map() and filter() ---")
        print(f"  Balances         : {balances}")
        print(f"  After 5% interest: {with_interest}")
        print(f"  High-value (>5k) : {[c['name'] for c in high_value]}")

        # --- Decorators ---
        # A decorator wraps a function to inject behaviour before/after it.
        # You've already used two: @property and @classmethod in Section 1.
        # Here's how to write one from scratch — a useful timing decorator.

        def timer(func):
            """Wraps func to print how long it took to execute."""
            def wrapper(*args, **kwargs):
                start   = time.time()
                result  = func(*args, **kwargs)
                elapsed = (time.time() - start) * 1000
                print(f"    [{func.__name__}] finished in {elapsed:.2f}ms")
                return result
            return wrapper

        @timer
        def process_batch(records):
            """Simulate a batch processing job — sum all balances."""
            return sum(r["balance"] for r in records)

        print(f"\n  --- Decorator: @timer ---")
        total = process_batch(customers)
        print(f"  Total batch balance: Rs {total:,}")

        # TRAINER: Pause here and point back to Section 1.
        # "We used @property and @classmethod. Now you know those
        # are just Python's built-in decorators doing exactly this
        # — wrapping a function to change how it behaves."


# ============================================================
# SECTION 3 — Modules & APIs
# ============================================================
# Every AI agent talks to the outside world through APIs.
# requests is the standard library for HTTP calls in Python.
# We also show how to wrap an API in a class — the pattern
# you'll use for the Claude API, payment gateways, everything.

class ApiClient:
    """
    A reusable wrapper around an HTTP API.
    Good OOP design: the messy HTTP details live HERE, not
    scattered all over your agent code.
    """

    BASE_URL = "https://jsonplaceholder.typicode.com"  # free public test API

    def __init__(self, timeout=5):
        self.timeout  = timeout
        self._headers = {"Content-Type": "application/json"}

    def get(self, endpoint, params=None):
        """Make a GET request and return parsed JSON."""
        url = f"{self.BASE_URL}{endpoint}"
        response = requests.get(url, params=params,
                                headers=self._headers, timeout=self.timeout)
        response.raise_for_status()     # raises on 4xx/5xx
        return response.json()

    def post(self, endpoint, payload):
        """Make a POST request and return parsed JSON."""
        url = f"{self.BASE_URL}{endpoint}"
        response = requests.post(url, json=payload,
                                 headers=self._headers, timeout=self.timeout)
        response.raise_for_status()
        return response.json()


class ModulesAndAPIsLesson:
    """Phase 2, Topic 3: pip, requests, wrapping APIs in classes"""

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 3 — Modules & APIs  (requests)")
        print("=" * 55)

        if not REQUESTS_OK:
            print("  [skipped — install requests: pip install requests]")
            return

        client = ApiClient(timeout=5)

        # --- GET request: fetch a resource ---
        print(f"\n  --- GET: fetch a user record ---")
        try:
            user = client.get("/users/1")
            print(f"  Name    : {user['name']}")
            print(f"  Email   : {user['email']}")
            print(f"  Company : {user['company']['name']}")
        except Exception as e:
            print(f"  Request failed: {e}")

        # --- POST request: create a resource ---
        print(f"\n  --- POST: create a new transaction record ---")
        try:
            payload = {
                "account_no"  : 10042837,
                "amount"      : 1200.00,
                "description" : "Salary credit",
                "currency"    : "INR"
            }
            result = client.post("/posts", payload)
            print(f"  Created record id: {result.get('id')}")
            print(f"  Payload sent:\n{json.dumps(payload, indent=4)}")
        except Exception as e:
            print(f"  Request failed: {e}")

        # TRAINER: Point out that client.get() and client.post()
        # hide ALL the HTTP complexity. The agent code just calls
        # client.get("/balances/12345") — clean, readable, testable.
        # This is exactly how you'll wrap the Claude API in Phase 4.


# ============================================================
# SECTION 4 — numpy
# ============================================================
# numpy is the maths engine under almost all of ML.
# scikit-learn, PyTorch, TensorFlow — all built on numpy arrays.
# You don't need to master it, but you need to be comfortable
# with arrays and vectorised operations before touching ML.

class NumpyLesson:
    """Phase 2, Topic 4: Numerical computation with numpy"""

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 4 — numpy: Fast Numerical Computing")
        print("=" * 55)

        if not NUMPY_OK:
            print("  [skipped — install numpy: pip install numpy]")
            return

        # --- Arrays vs lists ---
        # A numpy array looks like a list but math on it is
        # 10-100x faster and you never need to write a loop.
        daily_balances = np.array([12430, 11980, 13200, 13100, 14500, 14200, 15000])
        txn_amounts    = np.array([250.0, -45.5, 1200.0, -980.0, 75.25, -200.0, 5000.0])

        print(f"\n  --- Array basics ---")
        print(f"  daily_balances : {daily_balances}")
        print(f"  dtype          : {daily_balances.dtype}")
        print(f"  shape          : {daily_balances.shape}  <- (7,) means 1D, 7 elements")

        # --- Vectorised operations — no loops needed ---
        # The operation applies to EVERY element simultaneously.
        print(f"\n  --- Vectorised Operations ---")
        print(f"  All balances * 1.05 : {np.round(daily_balances * 1.05, 2)}")
        print(f"  Above-average days  : {daily_balances[daily_balances > daily_balances.mean()]}")

        # --- Statistics in one line ---
        print(f"\n  --- 7-Day Balance Statistics ---")
        print(f"  Mean   : Rs {np.mean(daily_balances):,.2f}")
        print(f"  Median : Rs {np.median(daily_balances):,.2f}")
        print(f"  Std Dev: Rs {np.std(daily_balances):,.2f}")
        print(f"  Min    : Rs {np.min(daily_balances):,}")
        print(f"  Max    : Rs {np.max(daily_balances):,}")

        # --- Boolean masking (filter without a loop) ---
        credits = txn_amounts[txn_amounts > 0]
        debits  = txn_amounts[txn_amounts < 0]

        print(f"\n  --- Boolean Masking ---")
        print(f"  Transactions   : {txn_amounts}")
        print(f"  Credits        : {credits}")
        print(f"  Debits         : {debits}")
        print(f"  Net            : Rs {np.sum(txn_amounts):+,.2f}")

        # --- 2D arrays (matrices) ---
        # Rows = customers, Columns = [balance, credit_score, age]
        # THIS is the shape scikit-learn expects. Call it a feature matrix.
        feature_matrix = np.array([
            [12430, 742, 34],
            [ 3200, 601, 28],
            [54000, 810, 45],
            [ 1100, 558, 22],
        ])

        print(f"\n  --- 2D Feature Matrix ---")
        print(f"  Shape: {feature_matrix.shape}  <- (4 samples, 3 features)")
        print(f"  All balances (col 0)     : {feature_matrix[:, 0]}")
        print(f"  All credit scores (col 1): {feature_matrix[:, 1]}")
        print(f"  Customer row 2 (Ananya)  : {feature_matrix[2, :]}")
        print(f"  Mean credit score        : {np.mean(feature_matrix[:, 1]):.1f}")

        # TRAINER: Hold up the shape (4, 3) and say:
        # "In ML this is called X — the feature matrix.
        # 4 samples (customers), 3 features (columns).
        # scikit-learn's model.fit(X, y) expects exactly this shape.
        # Every ML model you train in Phase 4 starts with a numpy
        # array that looks exactly like feature_matrix above."


# ============================================================
# SECTION 5 — pandas
# ============================================================
# pandas is the Swiss Army knife of data engineering.
# Before you can train an ML model, you need clean data.
# Before you have clean data, you need pandas.
# A pandas DataFrame is a spreadsheet you can program.

class PandasLesson:
    """Phase 2, Topic 5: Tabular data with pandas"""

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 5 — pandas: Tabular Data")
        print("=" * 55)

        if not PANDAS_OK:
            print("  [skipped — install pandas: pip install pandas]")
            return

        # --- Creating a DataFrame from a dict ---
        data = {
            "customer"     : ["Priya", "Ravi", "Ananya", "Kiran", "Meera"],
            "account_type" : ["Savings", "Current", "Savings", "Current", "Savings"],
            "balance"      : [12430, 3200, 54000, 1100, 8750],
            "credit_score" : [742, 601, 810, 558, 695],
            "txn_count"    : [18, 42, 7, 91, 33],
            "is_active"    : [True, True, False, True, True],
        }
        df = pd.DataFrame(data)

        print(f"\n  --- Full DataFrame ---")
        print(df.to_string(index=False))
        print(f"\n  Shape: {df.shape}  <- (rows, columns)")

        # --- .describe() — instant statistical summary ---
        print(f"\n  --- df.describe() ---")
        print(df[["balance", "credit_score", "txn_count"]].describe().round(1).to_string())

        # --- Selecting columns ---
        # Single column returns a Series; list of columns returns a DataFrame
        print(f"\n  --- Column selection ---")
        print(f"  All credit scores: {df['credit_score'].tolist()}")
        subset = df[["customer", "balance", "credit_score"]]
        print(f"\n  Subset view:")
        print(subset.to_string(index=False))

        # --- Filtering rows ---
        print(f"\n  --- Filtering Rows ---")
        high_balance   = df[df["balance"] > 5000]
        good_credit    = df[df["credit_score"] >= 700]
        active_savings = df[(df["is_active"]) & (df["account_type"] == "Savings")]

        print(f"  Balance > 5000:")
        print(high_balance[["customer", "balance"]].to_string(index=False))

        print(f"\n  Credit score >= 700:")
        print(good_credit[["customer", "credit_score"]].to_string(index=False))

        print(f"\n  Active Savings accounts:")
        print(active_savings[["customer", "account_type"]].to_string(index=False))

        # --- Adding / transforming columns ---
        print(f"\n  --- Adding Columns ---")
        df["risk_tier"]    = df["credit_score"].apply(
            lambda s: "Low" if s >= 750 else ("Medium" if s >= 650 else "High")
        )
        df["avg_txn_size"] = (df["balance"] / df["txn_count"]).round(2)

        print(df[["customer", "credit_score", "risk_tier", "avg_txn_size"]].to_string(index=False))

        # --- GroupBy: aggregate data by a category ---
        print(f"\n  --- GroupBy: account_type ---")
        summary = df.groupby("account_type").agg(
            num_customers = ("customer",     "count"),
            avg_balance   = ("balance",      "mean"),
            avg_score     = ("credit_score", "mean"),
            total_balance = ("balance",      "sum"),
        ).round(2)
        print(summary.to_string())

        # --- Handling missing data (it WILL happen in the real world) ---
        print(f"\n  --- Missing Data ---")
        df_gaps = df.copy()
        df_gaps.loc[1, "credit_score"] = None
        df_gaps.loc[3, "balance"]      = None

        print(f"  Nulls per column:\n{df_gaps.isnull().sum().to_string()}")

        # Fill numeric nulls with the column mean
        df_gaps["credit_score"] = df_gaps["credit_score"].fillna(
            df["credit_score"].mean()
        )
        df_gaps["balance"] = df_gaps["balance"].fillna(0)

        print(f"  After fillna: total nulls = {df_gaps.isnull().sum().sum()}")

        # --- Sort ---
        print(f"\n  --- Sorted by balance (desc) ---")
        ranked = df.sort_values("balance", ascending=False)
        print(ranked[["customer", "balance", "risk_tier"]].to_string(index=False))

        # TRAINER: Run groupby output and say:
        # "This is what a data engineer does before handing data to a model —
        # clean, group, aggregate, fill gaps.
        # In Phase 4 we feed this exact DataFrame into scikit-learn.
        # The model doesn't care about customer names. It sees feature_matrix."


# ============================================================
# SECTION 6 — async / await
# ============================================================
# Normal Python does one thing at a time — synchronous.
# If you call 3 slow APIs one after another, you wait for each.
# async lets you fire all 3 at once and collect when they're ready.
#
# For AI agents: your agent might call the Claude API, look up a
# customer record, AND check a fraud database — all in one turn.
# asyncio.gather() does all three in the time of the slowest one.

class AsyncLesson:
    """Phase 2, Topic 6: async / await basics"""

    async def _fetch_balance(self, customer_id):
        """Simulates a slow database call (100ms network latency)."""
        await asyncio.sleep(0.1)
        balances = {101: 12430.75, 102: 3200.00, 103: 54000.00}
        return balances.get(customer_id, 0.0)

    async def _fetch_credit_score(self, customer_id):
        """Simulates calling a credit bureau API (150ms latency)."""
        await asyncio.sleep(0.15)
        scores = {101: 742, 102: 601, 103: 810}
        return scores.get(customer_id, 0)

    async def _enrich_customer(self, customer_id):
        """
        Fetch balance AND credit score in parallel using asyncio.gather().
        Total time = max(100ms, 150ms) = 150ms, not 250ms.
        """
        balance, score = await asyncio.gather(
            self._fetch_balance(customer_id),
            self._fetch_credit_score(customer_id),
        )
        return {"id": customer_id, "balance": balance, "score": score}

    async def _demo(self):
        print(f"\n  --- Sequential vs Parallel ---")

        # Sequential: wait for each customer before starting the next
        t0 = time.time()
        for cid in [101, 102, 103]:
            await self._enrich_customer(cid)
        sequential_ms = (time.time() - t0) * 1000

        # Parallel: start all three at once, wait for all to finish
        t0 = time.time()
        profiles = await asyncio.gather(
            self._enrich_customer(101),
            self._enrich_customer(102),
            self._enrich_customer(103),
        )
        parallel_ms = (time.time() - t0) * 1000

        print(f"  Sequential time : {sequential_ms:.0f}ms")
        print(f"  Parallel time   : {parallel_ms:.0f}ms")
        print(f"  Speedup         : {sequential_ms / parallel_ms:.1f}x faster")

        print(f"\n  Enriched customer profiles:")
        for p in profiles:
            print(f"    Customer {p['id']}: "
                  f"balance=Rs {p['balance']:,.2f}  score={p['score']}")

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 6 — async / await")
        print("=" * 55)

        print("""
  Mental model:
    sync  = "Order coffee. Stand at counter. Wait. Get coffee. Sit down."
    async = "Order coffee. Sit down. Check email. Get notified when ready."

  async def  = this function can be paused mid-run
  await      = "pause here until this coroutine finishes"
  gather()   = "start all of these at once, wait for all to finish"
        """)

        # asyncio.run() is the entry point for all async code in Python 3.7+
        asyncio.run(self._demo())

        # TRAINER: The speedup number is the moment that lands.
        # Then say: "In Phase 4, your agent will call Claude, check
        # the customer DB, and post to Slack — all in one gather().
        # You get all three results in the time it takes to do the
        # slowest one. That is the agentic pattern."


# ============================================================
# MAIN RUNNER
# ============================================================

class Phase2Runner:
    """
    Runs all Phase 2 sections in order.
    Run a single section standalone with e.g.:
        NumpyLesson().run()
    """

    def __init__(self):
        self.lessons = [
            OOPLesson(),
            AdvancedPythonLesson(),
            ModulesAndAPIsLesson(),
            NumpyLesson(),
            PandasLesson(),
            AsyncLesson(),
        ]

    def run_all(self):
        print("\n" + "#" * 55)
        print("#  Weekend Warriors — Phase 2: Intermediate Python #")
        print("#" * 55)

        for lesson in self.lessons:
            lesson.run()

        print("\n" + "#" * 55)
        print("#  Phase 2 done. You are no longer a beginner.    #")
        print("#" * 55 + "\n")


if __name__ == "__main__":
    runner = Phase2Runner()
    runner.run_all()
