# ============================================================
#  03_foundations.py
#  Weekend Warriors — Phase 1: Python Foundations
#
#  Alright team, this is the BIG one. Every concept in this
#  file is a building block your future AI agent will use.
#  We're using MAZE Bank examples throughout so it stays
#  relevant to your day jobs.
#
#  Covers:
#    1. Variables & Data Types
#    2. Control Flow  (if / elif / else)
#    3. Loops         (for & while)
#    4. Data Structures (list, dict, tuple, set)
#    5. Functions
#    6. Error Handling  (try / except)
#    7. File I/O        (text & JSON)
#
#  Run it:  python 03_foundations.py
# ============================================================

import json
import os


# ============================================================
# SECTION 1 — Variables & Data Types
# ============================================================
# A variable is just a labelled box where you store a value.
# Python figures out the type automatically — no need to write
# "int x = 5" like you would in Java or C#.

class VariablesAndTypes:
    """
    Phase 1, Topic 2: Variables & Data Types
    Context: basic MAZE Bank customer account data
    """

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 1 — Variables & Data Types")
        print("=" * 55)

        # --- Integers (whole numbers, no decimal point) ---
        account_number   = 10042837
        credit_score     = 742
        num_transactions = 18

        # --- Floats (numbers with a decimal point) ---
        account_balance  = 12430.75
        interest_rate    = 0.0725       # 7.25% stored as a decimal

        # --- Strings (text — always in quotes) ---
        customer_name    = "Priya Sharma"
        account_type     = "Savings"

        # --- Booleans (True or False — the computer's yes/no) ---
        is_active        = True
        is_overdrawn     = False

        # f-strings: the cleanest way to mix variables into text
        # Note the :, format codes — .2f means 2 decimal places
        print(f"\n  Customer      : {customer_name}")
        print(f"  Account No.   : {account_number}")
        print(f"  Balance       : ${account_balance:,.2f}")
        print(f"  Credit Score  : {credit_score}")
        print(f"  Interest Rate : {interest_rate * 100:.2f}%")
        print(f"  Account Active: {is_active}")

        # type() tells you what kind of thing a variable holds
        # Your best friend when debugging unexpected behaviour
        print("\n  --- type() check ---")
        print(f"  type(account_balance) = {type(account_balance)}")
        print(f"  type(customer_name)   = {type(customer_name)}")
        print(f"  type(is_active)       = {type(is_active)}")

        # TRAINER: Ask the group — what does this print?
        #   print(is_active + 1)
        # Spoiler: 2. Because True == 1 in Python. Never fails
        # to get a reaction from the room.


# ============================================================
# SECTION 2 — Control Flow
# ============================================================
# Control flow is how Python makes decisions.
# Every loan approval system, fraud flag, or risk model
# is ultimately a giant chain of if/elif/else under the hood.

class ControlFlow:
    """
    Phase 1, Topic 3: Control Flow
    Context: MAZE Bank loan eligibility checker
    """

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 2 — Control Flow  (if / elif / else)")
        print("=" * 55)

        credit_score   = 680
        annual_income  = 85000
        existing_debt  = 12000

        print(f"\n  Applicant credit score : {credit_score}")
        print(f"  Annual income          : ${annual_income:,}")
        print(f"  Existing debt          : ${existing_debt:,}")

        # --- Basic if / elif / else ---
        # Python uses INDENTATION to define blocks — not curly braces.
        # Get the indent wrong and the code silently does the wrong thing.
        print("\n  --- Loan Eligibility Result ---")
        if credit_score >= 750:
            print("  APPROVED — Premium rate (6.5%)")
        elif credit_score >= 680:
            print("  APPROVED — Standard rate (9.2%)")
        elif credit_score >= 600:
            print("  CONDITIONAL — Needs co-applicant")
        else:
            print("  DECLINED  — Credit score too low")

        # --- 'and' / 'or' for combining conditions ---
        debt_to_income = existing_debt / annual_income
        print(f"\n  Debt-to-income ratio: {debt_to_income:.1%}")

        if credit_score >= 680 and debt_to_income < 0.40:
            print("  Debt check: PASSED")
        else:
            print("  Debt check: FAILED — ratio too high or score too low")

        # --- 'not' reverses True/False ---
        is_blacklisted = False
        if not is_blacklisted:
            print("  Fraud check: CLEAR")

        # TRAINER: Draw the decision tree on the whiteboard FIRST.
        # Then show the code. The group will literally see the
        # if/elif map to branches on the tree. Big lightbulb moment.
        # Then say: "In Phase 4, ML just learns where to draw these
        # threshold lines from data — instead of us hard-coding them."


# ============================================================
# SECTION 3 — Loops
# ============================================================
# Loops let you repeat work without copy-pasting 100 times.
# An AI agent's core pattern is: think → act → observe → repeat.
# That is literally a while loop.

class Loops:
    """
    Phase 1, Topic 4: Loops
    Context: processing MAZE Bank transaction lists
    """

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 3 — Loops  (for & while)")
        print("=" * 55)

        transactions = [250.00, -45.50, 1200.00, -980.00, 75.25]

        # --- for loop: walk through every item in a collection ---
        print("\n  --- FOR loop: transaction summary ---")
        total = 0
        for amount in transactions:
            direction = "CREDIT" if amount > 0 else "DEBIT"
            print(f"    {direction}: ${abs(amount):>8.2f}")
            total += amount
        print(f"    Net movement: ${total:+.2f}")

        # --- enumerate: when you need the index AND the value ---
        # Use this more than you think you will
        print("\n  --- enumerate: transactions numbered ---")
        for i, amount in enumerate(transactions, start=1):
            print(f"    Txn #{i}: ${amount:+.2f}")

        # --- while loop: keep going until a condition turns False ---
        # Classic use: retry logic, queue draining, agent loops
        print("\n  --- WHILE loop: draining payment queue ---")
        payment_queue = [100, 200, 50, 75]
        processed_total = 0

        while len(payment_queue) > 0:
            payment = payment_queue.pop(0)       # take from the front
            processed_total += payment
            print(f"    Processed: ${payment} | Running total: ${processed_total}")

        print(f"    Queue empty. Total processed: ${processed_total}")

        # --- break vs continue ---
        # break  = stop the whole loop immediately
        # continue = skip the rest of THIS round, go to the next
        print("\n  --- break & continue: flagging large transactions ---")
        for amount in [120, 340, 750, 90, 1200]:
            if amount > 500:
                print(f"    ALERT: ${amount} — flagging for review")
                continue     # don't process it, move on
            print(f"    OK: ${amount}")

        # TRAINER: Before showing the continue block, ask the group
        # to predict the output. Gets people leaning in.


# ============================================================
# SECTION 4 — Data Structures
# ============================================================
# THIS is the most important section for AI work.
# When Claude returns a response to your agent, it arrives
# as a Python dictionary. Full stop. Learn dicts cold.

class DataStructures:
    """
    Phase 1, Topic 5: Data Structures
    Context: MAZE Bank customer profile and transaction history
    """

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 4 — Data Structures")
        print("=" * 55)

        # --------------------------------------------------
        # LIST — ordered, changeable, allows duplicates
        # Use it for: sequences, histories, to-do queues
        # --------------------------------------------------
        print("\n  --- LIST: transaction history ---")
        history = [250.00, -45.50, 1200.00, -980.00, 75.25]

        history.append(-200.00)          # add to the end
        history.insert(0, 5000.00)       # add at position 0

        print(f"  Full history : {history}")
        print(f"  Count        : {len(history)}")
        print(f"  Largest txn  : ${max(history):,.2f}")
        print(f"  Last 3 txns  : {history[-3:]}")   # slicing

        # --------------------------------------------------
        # DICT — key-value pairs, like a labelled filing cabinet
        # Use it for: structured records, API responses, JSON
        # THIS IS THE ONE. Memorise the syntax.
        # --------------------------------------------------
        print("\n  --- DICT: customer profile ---")
        customer = {
            "name"         : "Priya Sharma",
            "account_no"   : 10042837,
            "balance"      : 12430.75,
            "credit_score" : 742,
            "is_active"    : True,
            "recent_txns"  : [250.00, -45.50, 75.25]   # list inside dict!
        }

        print(f"  Name    : {customer['name']}")
        print(f"  Balance : ${customer['balance']:,.2f}")

        # Add a new key, update an existing one
        customer["tier"]     = "Gold"
        customer["balance"] += 500.00       # deposit

        print(f"  Tier    : {customer['tier']}")
        print(f"  New bal : ${customer['balance']:,.2f}")

        # Iterate over all key-value pairs
        print("\n  Full profile:")
        for key, value in customer.items():
            print(f"    {key:15s}: {value}")

        # .get() is safer than [] — returns None instead of crashing
        # when the key doesn't exist
        phone = customer.get("phone", "not on file")
        print(f"\n  Phone on file: {phone}")

        # --------------------------------------------------
        # TUPLE — ordered, IMMUTABLE (cannot be changed)
        # Use it for: things that must never change after creation
        # e.g. account opening details, database primary keys
        # --------------------------------------------------
        print("\n  --- TUPLE: immutable account record ---")
        opening = ("Priya Sharma", "2019-03-14", "Savings", 10042837)
        name, date, acc_type, acc_no = opening      # unpacking

        print(f"  Opened by  : {name} on {date}")
        print(f"  Type / No. : {acc_type} / {acc_no}")

        # --------------------------------------------------
        # SET — unordered, NO duplicates, fast membership test
        # Use it for: unique values, quick "is X in here?" checks
        # e.g. unique merchants, unique error codes seen
        # --------------------------------------------------
        print("\n  --- SET: unique merchants visited ---")
        all_visits       = ["Swiggy", "Amazon", "Swiggy", "Zomato", "Amazon", "Swiggy"]
        unique_merchants = set(all_visits)

        print(f"  All visits    : {all_visits}")
        print(f"  Unique only   : {unique_merchants}")
        print(f"  Visited Amazon? {'Amazon' in unique_merchants}")

        # Set math — incredibly useful for comparing two periods
        last_month = {"Swiggy", "Amazon", "Netflix"}
        this_month = {"Swiggy", "Zomato", "Netflix", "Uber"}

        new_merchants   = this_month - last_month
        loyal_merchants = this_month & last_month

        print(f"\n  New merchants this month : {new_merchants}")
        print(f"  Seen in both months      : {loyal_merchants}")

        # TRAINER: Show a raw Claude API JSON response on screen.
        # Point out it's just a dict when Python loads it.
        # "response['content'] — that's all it is."


# ============================================================
# SECTION 5 — Functions
# ============================================================
# Functions package logic for reuse. The BIG reveal for later:
# every "tool" you hand to an AI agent in Phase 4 is a Python
# function. The AI reads the docstring to know what it does.

class Functions:
    """
    Phase 1, Topic 6: Functions
    Context: MAZE Bank account utilities
    """

    def calculate_emi(self, principal, annual_rate, months):
        """
        Calculate monthly EMI (Equated Monthly Instalment).
        Formula: P * r*(1+r)^n / ((1+r)^n - 1)
        """
        r   = annual_rate / 12      # convert annual rate to monthly
        emi = principal * r * (1 + r)**months / ((1 + r)**months - 1)
        return round(emi, 2)

    def apply_interest(self, balance, rate=0.035):
        """
        Apply quarterly interest to a balance.
        Default rate is 3.5% — can be overridden per account tier.
        """
        return round(balance * (1 + rate), 2)

    def analyse_account(self, transactions):
        """
        Return a summary of transactions.
        Returns a tuple: (total, average, count)
        """
        total   = sum(transactions)
        average = total / len(transactions)
        count   = len(transactions)
        return total, average, count       # returning multiple values

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 5 — Functions")
        print("=" * 55)

        # Calling calculate_emi with explicit arguments
        emi = self.calculate_emi(principal=500000, annual_rate=0.085, months=60)
        print(f"\n  --- EMI Calculator ---")
        print(f"  Loan: Rs 5,00,000 at 8.5% for 60 months")
        print(f"  Monthly EMI: Rs {emi:,}")

        # Default parameter — rate uses 3.5% unless told otherwise
        balance     = 25000
        new_bal     = self.apply_interest(balance)
        new_bal_vip = self.apply_interest(balance, rate=0.05)

        print(f"\n  --- Interest Calculator ---")
        print(f"  Starting balance  : Rs {balance:,}")
        print(f"  Standard (3.5%)   : Rs {new_bal:,}")
        print(f"  VIP tier (5%)     : Rs {new_bal_vip:,}")

        # Multiple return values — unpack them directly
        txns = [250.00, -45.50, 1200.00, -980.00, 75.25]
        total, avg, count = self.analyse_account(txns)

        print(f"\n  --- Account Analysis ---")
        print(f"  Transactions : {count}")
        print(f"  Net total    : ${total:+.2f}")
        print(f"  Average      : ${avg:+.2f}")

        # TRAINER: This is the Phase 4 foreshadow moment.
        # Hold up calculate_emi and say:
        # "In Week 6, we register this function as a Claude tool.
        # The model reads the docstring, decides when to call it,
        # passes the right numbers, and reports the result back.
        # That IS agentic AI. You just wrote an agent tool."


# ============================================================
# SECTION 6 — Error Handling
# ============================================================
# Things WILL go wrong in production. APIs time out. Files
# vanish. Users type "two hundred" where a number is expected.
# try/except stops one bad moment from crashing everything.

class ErrorHandling:
    """
    Phase 1, Topic 7: Error Handling
    Context: MAZE Bank payment processor
    """

    def safe_divide(self, numerator, denominator):
        """Division that won't bring down the app on zero."""
        try:
            return numerator / denominator
        except ZeroDivisionError:
            print("    ERROR: cannot divide by zero — returning None")
            return None

    def process_payment(self, amount, balance):
        """
        Attempt a debit payment.
        Raises ValueError for bad input, Exception for insufficient funds.
        """
        if amount <= 0:
            raise ValueError(f"Amount must be positive, got {amount}")
        if amount > balance:
            raise Exception(f"Insufficient funds: need ${amount}, have ${balance}")
        return balance - amount

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 6 — Error Handling  (try / except)")
        print("=" * 55)

        # --- Safe division ---
        print("\n  --- safe_divide ---")
        print(f"    100 / 4  = {self.safe_divide(100, 4)}")
        print(f"    100 / 0  = {self.safe_divide(100, 0)}")

        # --- Catching different error types ---
        print("\n  --- Payment processor ---")
        test_cases = [
            (500,  2000),    # normal payment
            (-50,  2000),    # negative amount — bad input
            (3000, 2000),    # amount exceeds balance
        ]

        for amount, balance in test_cases:
            try:
                new_bal = self.process_payment(amount, balance)
                print(f"    Rs {amount} payment: OK | New balance: Rs {new_bal}")
            except ValueError as e:
                # Catch specific, known error types first
                print(f"    ValueError — {e}")
            except Exception as e:
                # Catch anything else as a fallback
                print(f"    Payment failed — {e}")
            finally:
                # 'finally' ALWAYS runs — even if an exception was raised.
                # Production code logs here, closes DB connections, etc.
                pass

        # --- Safe type conversion from user input ---
        print("\n  --- Safe conversion of raw input ---")
        raw_inputs = ["1500", "two hundred", "750", None]

        for raw in raw_inputs:
            try:
                value = float(raw)
                print(f"    '{raw}' -> Rs {value:,.2f}")
            except (TypeError, ValueError):
                print(f"    '{raw}' -> could not parse, skipping")

        # TRAINER: Ask the team — what should our MAZE Bank agent do
        # when the payment API returns a 500 error? Crash? Retry 3
        # times with back-off? Escalate to a human? The answer is
        # in how you write this try/except block. Design it now,
        # not in prod.


# ============================================================
# SECTION 7 — File I/O
# ============================================================
# If your agent can't write anything down, it forgets everything
# the moment the program stops. Files are the simplest form of
# persistent memory. We'll upgrade to databases later — but the
# read/write pattern is identical. Read it. Write it. Remember it.

class FileIO:
    """
    Phase 1, Topic 8: File I/O
    Context: saving MAZE Bank reports and customer state
    """

    def run(self):
        print("\n" + "=" * 55)
        print("  SECTION 7 — File I/O  (text & JSON)")
        print("=" * 55)

        # --- Writing a plain text file ---
        # 'with open(...)' automatically closes the file when done,
        # even if an error happens inside the block. Always use this.
        report_path = "maze_bank_report.txt"

        print(f"\n  --- Writing text report to {report_path} ---")
        with open(report_path, "w") as f:
            f.write("MAZE Bank — Daily Transaction Report\n")
            f.write("=" * 40 + "\n")
            f.write("Account : Priya Sharma  (10042837)\n")
            f.write("Date    : 2026-06-13\n\n")
            f.write("Txn 1: +$1,200.00  Salary credit\n")
            f.write("Txn 2:    -$45.50  Swiggy order\n")
            f.write("Txn 3:   -$980.00  Rent\n")

        # --- Reading it back ---
        print("  Reading it back:\n")
        with open(report_path, "r") as f:
            content = f.read()
        print(content)

        # --- JSON: the language of APIs and AI responses ---
        # json.dump() writes a Python dict as JSON text
        # json.load() reads JSON text back as a Python dict
        customer_data = {
            "name"        : "Priya Sharma",
            "account_no"  : 10042837,
            "balance"     : 12930.50,
            "is_active"   : True,
            "transactions": [1200.00, -45.50, -980.00]
        }

        json_path = "maze_customer.json"
        print(f"  --- Writing customer JSON to {json_path} ---")
        with open(json_path, "w") as f:
            json.dump(customer_data, f, indent=4)   # indent=4 = pretty print

        print("  Reading JSON back:")
        with open(json_path, "r") as f:
            loaded = json.load(f)

        print(f"    Name         : {loaded['name']}")
        print(f"    Balance      : ${loaded['balance']:,.2f}")
        print(f"    Transactions : {loaded['transactions']}")

        # Tidy up the temp files
        os.remove(report_path)
        os.remove(json_path)
        print("\n  (Temp files cleaned up)")

        # TRAINER: Point at the json.dump / json.load pair and say:
        # "This is how you give an agent a memory file.
        # Write the agent's state to JSON at the end of each run.
        # Load it at the start of the next. That's persistent memory.
        # We'll do exactly this in Phase 4."


# ============================================================
# MAIN RUNNER
# ============================================================

class FoundationsRunner:
    """
    Runs all Phase 1 sections in order.
    Each section class also works standalone — you can do:
        lesson = ControlFlow()
        lesson.run()
    ...to focus on just one topic during practice.
    """

    def __init__(self):
        self.lessons = [
            VariablesAndTypes(),
            ControlFlow(),
            Loops(),
            DataStructures(),
            Functions(),
            ErrorHandling(),
            FileIO(),
        ]

    def run_all(self):
        print("\n" + "#" * 55)
        print("#  Weekend Warriors — Phase 1: Python Foundations  #")
        print("#" * 55)

        for lesson in self.lessons:
            lesson.run()

        print("\n" + "#" * 55)
        print("#  All sections complete. See you Saturday!        #")
        print("#" * 55 + "\n")


if __name__ == "__main__":
    runner = FoundationsRunner()
    runner.run_all()
