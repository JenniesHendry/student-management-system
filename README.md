# CLI Student Management System

## What it does

A beginner-friendly command-line application for adding, listing, searching, updating and deleting student records. It also calculates class statistics and saves records in `data.json`, so they remain available the next time the program runs.

## Project structure

| File | Responsibility |
|---|---|
| `main.py` | Menu loop, input, output, and calls to other modules |
| `models.py` | `Student` class and validation through `@property` |
| `operations.py` | Add, search, update, delete, list and statistics; no printing or disk access |
| `storage.py` | The only module that reads/writes `data.json` |
| `data.json` | Created automatically when the application saves for the first time |
| `.gitignore` | Excludes generated data and Python cache files |

## Why the project is split into four modules

- **Separation of concerns:** each file has one clear responsibility, making the program easier to understand and debug.
- **Testability:** operations can be tested using ordinary Python dictionaries without running the menu or touching files.
- **Single disk boundary:** keeping file access in `storage.py` prevents JSON and path-handling code from spreading throughout the project.
- **Reusable model:** `Student` validates data no matter which part of the program creates or updates an object.
- **Maintainability:** a future database can replace `storage.py` without rewriting the menu or student operations.

## Why a dictionary keyed by student ID?

A dictionary represents the rule that each student ID identifies one student. Looking up, adding or deleting a record by ID is typically O(1) average time. A list would require scanning records to find an ID and checking the whole list for duplicates (O(n)). A dictionary also makes uniqueness straightforward: the ID is the key.

## Validation and error handling

- IDs are converted to trimmed strings and cannot be empty.
- Names must contain at least one non-whitespace character.
- Marks must be numeric and between 0 and 100.
- Duplicate IDs are rejected.
- Invalid menu choices and invalid numeric input are handled without terminating the program.
- A missing `data.json` starts with an empty database.
- Corrupt or invalid JSON is reported; the original file is preserved and the program starts with an empty in-memory database. Restore a valid backup before saving if you need to retain those old records.

The pass threshold is **40 marks** (40 and above is a pass).

## How to run

1. Install Python 3.9 or later.
2. Keep all four `.py` files in the same folder.
3. Open a terminal in that folder.
4. Run:

```bash
python main.py
```

No third-party packages are required. The program creates `data.json` when it first saves.

## Example usage

```text
===== STUDENT MANAGEMENT SYSTEM =====
1. Add student
2. List students
3. Search student
4. Update student
5. Delete student
6. Statistics
0. Save and exit
Choose an option: 1
Student ID: S101
Student name: Anu
Marks (0-100): 85
Student added successfully.
Data saved.

Choose an option: 2
ID: S101 | Name: Anu | Marks: 85

Choose an option: 6
Students: 1
Average marks: 85.00
Highest marks: 85
Lowest marks: 85
Pass (40 and above): 1
Fail (below 40): 0
```

## Important design notes

`operations.py` functions return results/messages rather than printing. `main.py` decides how to show those results. `storage.py` converts JSON records into validated `Student` objects and back again. Saving uses a temporary file followed by replacement to reduce the chance of leaving a half-written JSON file.

## Suggested six-commit history

Use imperative-mood messages that describe a change:

```bash
git init
git add .gitignore
git commit -m "Add Python and data ignore rules"

git add models.py
git commit -m "Create validated student model"

git add operations.py
git commit -m "Implement student management operations"

git add storage.py
git commit -m "Add JSON persistence and recovery handling"

git add main.py
git commit -m "Build interactive student menu"

git add README.md INTERVIEW_ANSWERS.md
git commit -m "Document usage and prepare interview answers"
```

These are six meaningful commits; do not squash them into one generic `project` commit.
