

# Setting up virtual environment

## Step 1:

python -m venv .venv

## Step 1b: activate it

## Step 2:

pip install -r requirements.txt #install cowsay

# Step 3

```


(.venv) (base) somr@Soms-MacBook-Pro SteppingStone1Code % python
Python 3.11.4 (main, Jul  5 2023, 08:54:11) [Clang 14.0.6 ] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import cowsay
>>> cowsay.cow("Hello Humans")
  ____________
| Hello Humans |
  ============
            \
             \
               ^__^
               (oo)\_______
               (__)\       )\/\
                   ||----w |
                   ||     ||
>>> cowsay.cow("I live in India")
  _______________
| I live in India |
  ===============
               \
                \
                  ^__^
                  (oo)\_______
                  (__)\       )\/\
                      ||----w |
                      ||     ||
>>> 


```


# Step 4:  run python file

```
(.venv) (base) somr@Soms-MacBook-Pro SteppingStone1Code % python 01_cowsay.py 
  _____________
| Hello, World! |
  =============
             \
              \
                ^__^
                (oo)\_______
                (__)\       )\/\
                    ||----w |
                    ||     ||
All tests passed!

```