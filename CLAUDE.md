# Project context: Lyfter Python coursework

## Who I am
- Student in the Lyfter bootcamp (Costa Rica), course "Python Intermedio".
- I'm learning: explain every design decision and its "why" in **Spanish**. Code stays in English.
- If an assignment is ambiguous or incomplete, ask me before assuming.

## Repository
- GitHub: jorgr1820-hub/python-learning. This folder is my ONLY local copy: never clone it again, never copy folders or files to make "backups".
- macOS, Python 3, standard library only (no pip installs unless I ask).

## Branches (strict)
- One branch per Lyfter task, created from the latest `main` and named after the exercise folder path, e.g. `09_data_structures/data_structures_practice`. This is what I submit to Lyfter.
- `main`: protected. Changes only arrive by Pull Request from the task branch, merged with "Create a merge commit" (never squash or rebase).
- `test`: older working branch; don't commit to it unless I ask.
- Create a task branch only after I approve the plan.
- Never: push to main, force push, rewrite history, or delete branches (I delete merged branches myself).

## Folder structure (defined in past-exercises/README.md, follow it)
```
past-exercises/
├── 01_fundamentals/
├── 02_functions/
├── 03_dictionaries/        (student_control/ = v1, dictionary version)
├── 04_lists_and_loops/
├── 05_classes/             (extra_oop/, oop_pillars/, student_control/ = v2, class version)
├── 06_exceptions/
├── 07_files/               (txt/, csv/, json/)
├── 08_decorators/          (decorator_practice/)
└── 09_data_structures/     (data_structures_practice/)
Archivados/                 long-term summaries of each finished task (Spanish)
```
- Topic folders are `##_topic_name`. A new top-level folder only for a genuinely new topic (next number). Never for a project.
- A multi-file exercise goes in a subfolder inside its topic folder.
- File names: lowercase_with_underscores and describe what the file does (never `functions_1.py`).
- Data files (.txt, .csv, .json) live next to the code that reads them. Build paths with `os.path.join(os.path.dirname(os.path.abspath(__file__)), "file.csv")`, never `/Users/...`.
- Code, identifiers and code comments in English. Task READMEs and Archivados/ may be in Spanish.
- Classes in PascalCase, functions and variables in snake_case.

## Workflow for every Lyfter assignment
1. **Search first.** Before writing code, search the repo (class names, function names, topic) for existing work on this assignment. If it exists, tell me what's there and whether it already meets the spec. Do not duplicate.
2. **Plan.** Tell me the target folder and file names following the rules above, and wait for my OK.
3. **Implement to the letter.** Exact class, method and attribute names from the assignment, and the exact output shown in its examples.
4. **Test.** Create `test_<topic>.py` with `unittest` covering every example in the assignment plus error cases. Run it and show me the result.
5. **README.** Create README.md in the exercise folder with a traceability table: assignment requirement → where in the code → which test verifies it.
6. **Git safety.**
   - Move or rename with `git mv`, never copy-and-delete.
   - Never delete a file without asking me.
   - Before any reorganization, verify that no file content is lost.
7. **Commit** on the task branch with a descriptive message, push, open the PR to `main`, and give me the GitHub link to the folder for my Lyfter submission.
8. **Archive.** When the task is finished (code verified, PR opened, or I say `done` / `d`), create `Archivados/AAAA-MM-DD-tema-en-kebab-case.md` following Archivados/PLANTILLA.md. Keep every section; write "no aplica" if one doesn't apply. Add its line to the index in Archivados/README.md.

## Known state (December 2026)
- "Ejercicios Extra de Los 4 Pilares de OOP" (Employee, User/AdminUser/RegularUser, Vehicle/Car/Motorcycle) is DONE in past-exercises/05_classes/extra_oop/, with 13/13 tests passing.
- The README rule says comments in English, but oop_pillars/, extra_oop/ and student_control/model.py still have Spanish comments (pending decision: translate or relax the rule).
