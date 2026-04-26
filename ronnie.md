# Python for Beginners — 10-Week Syllabus

**Student:** Ronnie  
**Format:** 1-hour weekly lesson + homework assignments  
**Goal:** Build a solid foundation in Python programming, culminating in a small independent project.

---

## Week 1 — Getting Started: Python Basics & the REPL

### Lesson Topics

- What is programming? What is Python?
- Installing Python and VS Code (or confirming setup)
- Using the Python REPL (interactive interpreter)
- Your first script: `print("Hello, world!")`
- Variables and assignment (`name = "Ronnie"`, `age = 30`)
- Basic data types: `str`, `int`, `float`, `bool`
- Simple arithmetic: `+`, `-`, `*`, `/`, `//`, `%`, `**`
- Getting input from the user with `input()`
- Comments (`# this is a comment`)

### Key Concepts

- A variable is a label that points to a value.
- Python reads your code top to bottom, one line at a time.
- `input()` always returns a string — you must convert it with `int()` or `float()` if you need a number.

### Assignment

1. Write a script called `greeting.py` that asks the user for their name and age, then prints:  
   `Hello, <name>! You will be <age+1> next year.`
2. Write a script called `calculator.py` that asks for two numbers and prints their sum, difference, product, and quotient.
3. Experiment in the REPL: try dividing by zero, adding a string to an integer, and multiplying a string by a number. Write down what happens in each case.

---

## Week 2 — Strings & Making Decisions (if/elif/else)

### Lesson Topics

- String operations: concatenation (`+`), repetition (`*`), length (`len()`)
- String methods: `.upper()`, `.lower()`, `.strip()`, `.replace()`, `.startswith()`
- f-strings for formatting: `f"Hello, {name}!"`
- Indexing and slicing: `s[0]`, `s[-1]`, `s[1:4]`
- Comparison operators: `==`, `!=`, `<`, `>`, `<=`, `>=`
- Boolean logic: `and`, `or`, `not`
- `if`, `elif`, `else` statements
- Indentation matters — Python uses whitespace to define blocks

### Key Concepts

- Strings are sequences of characters; each character has an index starting at 0.
- An `if` block only runs when its condition is `True`.
- You can chain conditions with `elif`; `else` is the catch-all.

### Assignment

1. Write `password_checker.py`: ask the user for a password. If it's fewer than 8 characters, print "Too short". If it contains no digits, print "Must contain a number". Otherwise print "Password accepted". (Hint: use a `for` loop over the string and `.isdigit()`, or research the `any()` function.)
2. Write `grade.py`: ask for a test score (0–100) and print the letter grade (A: 90+, B: 80–89, C: 70–79, D: 60–69, F: below 60).
3. Write `shout.py`: ask the user for a sentence and print it back in ALL CAPS, reversed.

---

## Week 3 — Loops (for & while)

### Lesson Topics

- `for` loops with `range()`
- Iterating over strings with `for char in text:`
- Accumulator pattern (building up a result in a loop)
- `while` loops and when to use them
- `break` and `continue`
- Avoiding infinite loops
- Nested loops (brief intro)

### Key Concepts

- Use `for` when you know how many times to repeat; use `while` when you repeat until a condition changes.
- The accumulator pattern: initialise a variable before the loop, update it inside the loop, use it after the loop.

### Assignment

1. Write `fizzbuzz.py`: print numbers 1–100. For multiples of 3 print "Fizz", for multiples of 5 print "Buzz", for multiples of both print "FizzBuzz".
2. Write `guessing_game.py`: pick a random number between 1 and 50 (`import random; secret = random.randint(1, 50)`). Let the user guess until they get it right, telling them "Too high" or "Too low" each time. At the end, print how many guesses it took.
3. Write `multiplication_table.py`: ask the user for a number and print its multiplication table from 1 to 12, neatly formatted.
4. **Bonus:** Write `pyramid.py` that prints a pyramid of stars for a given height, e.g. height 4:

   ```
      *
     ***
    *****
   *******
   ```

---

## Week 4 — Lists & Tuples

### Lesson Topics

- Creating lists: `[1, 2, 3]`, `list()`
- Indexing and slicing (same rules as strings)
- Common list methods: `.append()`, `.insert()`, `.remove()`, `.pop()`, `.sort()`, `.reverse()`
- `len()`, `in` operator, `for item in my_list:`
- List comprehensions (gentle intro): `[x * 2 for x in numbers]`
- Tuples: immutable sequences `(1, 2, 3)`
- Unpacking: `a, b, c = (1, 2, 3)`

### Key Concepts

- Lists are mutable (you can change them); tuples are immutable (you can't).
- Lists are your go-to collection when you need an ordered group of items.
- List comprehensions are a concise way to transform or filter lists.

### Assignment

1. Write `shopping_list.py`: a loop that lets the user add items to a list, remove items, view the list, or quit. Use a menu like:

   ```
   1. Add item
   2. Remove item
   3. View list
   4. Quit
   ```

2. Write `stats.py`: ask the user to enter numbers (one per line, empty line to stop). Then print the count, sum, average, minimum, and maximum. Try to calculate these yourself before using built-in functions.
3. Write `unique.py`: given a list of words (you can hard-code it), print only the unique words in the order they first appeared. (Hint: build a new list, checking membership with `in`.)

---

## Week 5 — Dictionaries & Sets

### Lesson Topics

- Creating dictionaries: `{"name": "Ronnie", "age": 25}`
- Accessing, adding, updating, and deleting keys
- `.keys()`, `.values()`, `.items()`
- Looping over a dictionary
- The `in` operator for key lookup
- `.get()` with a default value
- Sets: `{1, 2, 3}`, set operations (union, intersection, difference)
- When to use a list vs. a dict vs. a set

### Key Concepts

- A dictionary maps keys to values — think of it like a real dictionary (word → definition).
- Keys must be immutable (strings, numbers, tuples). Values can be anything.
- Sets are unordered collections of unique items — great for membership testing and removing duplicates.

### Assignment

1. Write `word_count.py`: ask the user for a sentence and print how many times each word appears, using a dictionary. Example: `"the cat sat on the mat"` → `{"the": 2, "cat": 1, "sat": 1, "on": 1, "mat": 1}`.
2. Write `phonebook.py`: a mini contact book. The user can add a name/number pair, look up a name, delete a contact, or list all contacts. Store data in a dictionary.
3. Write `common_friends.py`: define two sets of friends (hard-coded is fine). Print their mutual friends, friends unique to each person, and all friends combined.

---

## Week 6 — Functions

### Lesson Topics

- Why functions? (reuse, readability, testing)
- Defining functions with `def`
- Parameters and arguments
- Return values vs. printing
- Default parameter values
- Scope: local vs. global variables
- Docstrings (`"""Describe what this function does."""`)
- Calling functions from other functions

### Key Concepts

- A function should do one thing and do it well.
- `return` gives a value back to the caller; `print` just displays text. Prefer `return`.
- Variables created inside a function are local — they don't exist outside it.

### Assignment

1. Refactor your `stats.py` from Week 4: write functions `mean(numbers)`, `minimum(numbers)`, `maximum(numbers)` that **return** their results. Call them from a `main()` function.
2. Write `temperature.py` with two functions: `celsius_to_fahrenheit(c)` and `fahrenheit_to_celsius(f)`. Write a small menu that lets the user choose a conversion direction and enter a value.
3. Write `is_palindrome(text)` — a function that returns `True` if the text reads the same forwards and backwards (ignoring case and spaces). Test it with several words and phrases.
4. Write `password_generator.py`: a function `generate_password(length=12)` that returns a random password containing uppercase, lowercase, digits, and symbols.

---

## Week 7 — File I/O & Error Handling

### Lesson Topics

- Opening files: `with open("file.txt") as f:`
- Reading: `.read()`, `.readline()`, `.readlines()`, iterating line by line
- Writing: `open("file.txt", "w")` and `open("file.txt", "a")`
- CSV files (brief intro with the `csv` module)
- Exceptions: `try`, `except`, `else`, `finally`
- Common exceptions: `ValueError`, `FileNotFoundError`, `KeyError`, `IndexError`
- Raising exceptions with `raise`

### Key Concepts

- Always use `with` to open files — it automatically closes them.
- `"w"` mode overwrites; `"a"` mode appends. Be careful!
- `try/except` lets your program handle errors gracefully instead of crashing.

### Assignment

1. Write `journal.py`: a program that appends a timestamped journal entry to `journal.txt` each time it runs. When run with no arguments, it should display all previous entries.
2. Write `csv_analyser.py`: read a CSV file (create a sample one with name, age, score columns). Print the average score and the name of the person with the highest score. Handle the case where the file doesn't exist.
3. Go back to `guessing_game.py` (Week 3) and add a high-score feature: save the best (lowest) number of guesses to a file, and tell the user if they beat the record.

---

## Week 8 — Modules, Packages & the Standard Library

### Lesson Topics

- What are modules? Importing with `import` and `from ... import`
- Creating your own modules (put functions in a `.py` file, import them elsewhere)
- The `if __name__ == "__main__":` pattern
- Useful standard library modules:
  - `os` and `pathlib` (file system)
  - `datetime` (dates and times)
  - `random` (random numbers)
  - `json` (reading/writing JSON)
  - `collections` (`Counter`, `defaultdict`)
- Installing third-party packages with `uv pip install`
- Virtual environments (what they are and why they matter)

### Key Concepts

- A module is just a `.py` file. A package is a folder of modules with an `__init__.py`.
- `if __name__ == "__main__":` lets a file work as both an importable module and a runnable script.
- Virtual environments keep project dependencies isolated.

### Assignment

1. Reorganise your previous assignments: create a `utils.py` module containing your `is_palindrome`, `mean`, `minimum`, `maximum` functions. Import and use them from a new script.
2. Write `birthday.py`: ask the user for their birth date, calculate their age in years and days, and tell them how many days until their next birthday. Use the `datetime` module.
3. Write `quiz.py`: store quiz questions and answers in a JSON file. The program loads the file, asks the questions in random order, scores the user, and saves results to another JSON file.

---

## Week 9 — Intro to Object-Oriented Programming (OOP)

### Lesson Topics

- What are classes and objects?
- Defining a class with `class`
- `__init__` (the constructor) and `self`
- Instance attributes and methods
- `__str__` and `__repr__` (making objects printable)
- Brief intro to inheritance (one parent, one child class)
- When to use classes vs. plain functions and dictionaries

### Key Concepts

- A class is a blueprint; an object is a specific instance built from that blueprint.
- `self` refers to the current instance — every method needs it as the first parameter.
- OOP is about bundling data and the functions that operate on that data together.

### Assignment

1. Write a `BankAccount` class with:
   - Attributes: `owner`, `balance` (default 0)
   - Methods: `deposit(amount)`, `withdraw(amount)` (don't allow overdraft), `__str__` (shows owner and balance)
   - Create a few accounts and test deposits/withdrawals.
2. Write a `Book` class and a `Library` class:
   - `Book` has `title`, `author`, `isbn`.
   - `Library` has a list of books and methods: `add_book()`, `remove_book()`, `search(query)` (searches title and author), `list_books()`.
3. **Bonus:** Create a `SavingsAccount` that inherits from `BankAccount` and adds an `interest_rate` attribute and an `apply_interest()` method.

---

## Week 10 — Putting It All Together: Final Project

### Lesson Topics

- Planning a project: breaking a problem into smaller pieces
- Code review of homework — common mistakes and improvements
- Debugging strategies (print statements, reading tracebacks, using a debugger)
- Next steps: where to go from here (web development, data science, automation, etc.)
- Brief tour of popular libraries: `requests`, `flask`, `pandas`, `pytest`

### Final Project — Choose One (or Propose Your Own)

**Option A — To-Do List App (CLI)**  
Build a command-line to-do app that:

- Stores tasks in a JSON file (title, done/not-done, date added)
- Supports commands: add, complete, delete, list (all / only incomplete)
- Uses functions or classes to organise the code
- Handles errors gracefully (missing file, bad input)

**Option B — Quiz Game**  
Build an expanded quiz game that:

- Reads questions from a file (JSON or CSV)
- Supports multiple categories and difficulty levels
- Tracks the user's score history across sessions
- Uses at least one class (e.g., `Question`, `Quiz`)

**Option C — Expense Tracker**  
Build a personal expense tracker that:

- Lets the user add expenses (amount, category, date, description)
- Stores data in a CSV or JSON file
- Can display a summary: total by category, monthly totals
- Uses functions and/or classes for clean organisation

### Project Requirements (All Options)

- Organised into functions or classes (no long scripts of bare code)
- At least one module/import you created yourself
- Error handling where appropriate
- A brief README explaining what it does and how to run it

---

## Tips for Success

- **Type the code yourself** — don't just read it. Muscle memory matters.
- **Break problems down** — if you're stuck, solve a smaller piece first.
- **Read the error messages** — Python's tracebacks tell you exactly what went wrong and where.
- **Experiment in the REPL** — it's the fastest way to test an idea.
- **Ask questions** — there are no silly questions when you're learning.

---

*Syllabus created for Ronnie's Python learning journey. Adjust pacing as needed — it's more important to understand each topic thoroughly than to rush through the schedule.*
