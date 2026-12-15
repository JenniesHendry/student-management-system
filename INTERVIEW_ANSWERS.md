# Interview Simulation — Student Management System

## 1. What does your project do?

It lets a user maintain student records from a simple terminal menu, including adding, finding, editing and deleting students, viewing class results, and keeping the records between runs.

## 2. Walk me through the architecture and why you split it that way.

I divided the application into four Python modules so that each part has one responsibility. `main.py` is the user interface. It displays the menu, reads input, calls the appropriate functions and prints the results. It does not contain JSON-reading or JSON-writing logic. `models.py` defines the `Student` class. Its properties validate the ID, name and marks whenever a value is assigned. It also provides `__str__` for readable display and `__repr__` for a developer-friendly representation.

`operations.py` contains the actual student operations: add, list, search, update, delete and statistics. These functions do not print or access files. That makes them easier to test independently. `storage.py` is the only module that touches the disk. It loads records from JSON and saves the dictionary back to JSON. This separation means that if I later replace JSON with SQLite, most of the application can remain unchanged.

## 3. Why a dictionary keyed by ID rather than a list?

A student ID is unique, so it is a natural dictionary key. Looking up a student by ID is typically O(1) on average with a dictionary, while a list normally needs an O(n) scan. A dictionary also makes duplicate detection simple: before inserting a student, I check whether the ID is already present. Deleting by ID is direct as well. A list could store the same information, but it would require more searching and extra duplicate-checking logic.

## 4. What was the hardest bug you hit, and how did you diagnose it?

A tricky issue was making sure an update did not partially change a student's record if the new marks or name were invalid. If I assigned the new name first and then discovered that the marks were outside the valid range, the object could be left half-updated. I addressed this by creating a temporary `Student` candidate using the proposed values. The model validates both values during construction. Only after that succeeds do I copy the validated values to the existing student. I diagnosed the problem by deliberately trying an empty name and marks above 100, then checking that the original record remained unchanged. This is a useful example of validating before mutating state.

## 5. What happens if data.json is corrupt?

`storage.py` catches expected file and JSON errors, including `JSONDecodeError`. It returns an empty in-memory dictionary and a warning message. The original corrupt file is left unchanged rather than being silently overwritten during loading. The user can see that loading failed and restore a valid backup. This is safer than allowing a traceback to terminate the program or silently pretending that the old records were recovered. A production version should also create timestamped backups and offer an explicit recovery workflow.

## 6. How would you scale this to 100,000 students?

I would move persistence from a single JSON file to a database such as SQLite for a local application or PostgreSQL for a multi-user service. I would add a unique constraint and an index on student ID, and indexes on fields used frequently for searching. Instead of loading every record into memory at startup, the application would request only the required rows. For a web or multi-user version, I would add an API layer, authentication, authorization, pagination and database transactions. I would also add automated unit and integration tests, structured logging, and backups. A dictionary is efficient for in-memory lookups, but a database is more appropriate for durable, concurrent access at this scale.

## 7. What would you change with another week?

I would add a SQLite repository implementation behind the existing storage boundary, with a migration command that imports the current `data.json` records into a database. I would define a small repository interface with methods such as `get_by_id`, `add`, `update`, `delete` and `list_page`, then implement it first for JSON and then for SQLite. I would add tests proving that both implementations follow the same behavior, including duplicate IDs, invalid marks and missing records. I would also add database transactions so an update either completes fully or does not change the stored record. This is a specific architectural improvement: it replaces whole-file reads and writes with indexed, transactional storage while keeping the command-line interface mostly unchanged.
