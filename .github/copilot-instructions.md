<!-- .github/copilot-instructions.md - guidance for AI coding agents -->
# Repository guidance for AI coding agents

Summary
- Small single-file Python repository. Primary source: `python1.py/class.py`.

Big picture
- This repo is not a multi-module app — it contains a single script used for experiments and learning.
- No services, no packaging, and no CI/tests discovered. Treat changes as lightweight and explicitly documented.

Key files
- `python1.py/class.py` — main script; contains typical beginner Python patterns and several syntax/logic issues. See example lines: [python1.py/class.py](python1.py/class.py#L1-L20).

Project-specific patterns and pitfalls
- Random number: the code incorrectly uses `random.rand(1,100)`; prefer `random.randint(1, 100)`.
- Variable names: `secrete_number` is a misspelling of `secret_number` — be conservative when renaming to avoid breaking examples.
- Counter increments: the script uses `attempt=+1` which resets instead of incrementing; use `attempt += 1`.
- Indentation & try/except placement: the `try:`/`except:` block and `while True:` loop are mis-indented; maintain consistent 4-space indentation.
- Error handling: broad `except:` is used; prefer `except Exception:` and log the exception when appropriate.

Developer workflows (how to run, debug, and test)
- Run the script locally:

```bash
python3 python1.py/class.py
```

- Quick debug with pdb:

```bash
python3 -m pdb python1.py/class.py
```

- Use VS Code Python extension to run or set breakpoints in `python1.py/class.py`.

When making changes
- Keep changes minimal and explain intent in the commit message — this repo is educational, not production.
- If fixing obvious syntax errors (e.g., `rand` → `randint`, indentation), include a short comment in the PR describing why.

Examples to reference when editing
- Fix random call:

```py
import random
secret_number = random.randint(1, 100)
```

- Fix increment and input handling:

```py
attempt = 0
while True:
    try:
        guess_no = int(input("Enter your number: "))
        attempt += 1
        <!-- .github/copilot-instructions.md - guidance for AI coding agents -->
        # Repository guidance for AI coding agents

        Summary
        - Small, single-file Python repository. Primary source: `python1.py/class.py`.

        Big picture
        - This is an educational script used for experiments and learning — not a multi-module application.
        - No services, packaging, or CI/tests are present. Treat changes as small, explicit, and well-documented.

        Key file
        - `python1.py/class.py` — single entrypoint. Inspect this file for the repository's logic and common bugs: [python1.py/class.py](python1.py/class.py#L1-L200).

        Project-specific patterns & common fixes
        - Wrong random call: replace `random.rand(1,100)` with `random.randint(1, 100)`.
        - Misspelled variable: `secrete_number` (typo for `secret_number`). Be conservative when renaming—update every reference and keep commit messages clear.
        - Counter bug: code uses `attempt =+ 1` or `attempt=+1` which resets the counter. Use `attempt += 1`.
        - Indentation issues: keep consistent 4-space indentation; verify `try`/`except` blocks and loop scopes.
        - Broad exception handling: avoid bare `except:`. Use `except Exception:` and log or print the exception for debugging.
        - Input validation: convert user input with `int()` inside a `try/except ValueError` block.

        How to run and debug
        - Run locally: `python3 python1.py/class.py`.
        - Debug with pdb: `python3 -m pdb python1.py/class.py`.
        - Use the VS Code Python extension to run or set breakpoints in `python1.py/class.py`.

        Editing guidelines
        - Keep changes minimal and focused. Add a short comment in the commit/PR explaining the intent (educational repo).
        - When fixing the above common issues, include a one-line note in the commit describing the fix (e.g., "Fix randint usage and increment bug").

        Small, copyable examples
        - Fix random generation:

        ```py
        import random
        secret_number = random.randint(1, 100)
        ```

        - Correct increment and input handling:

        ```py
        attempt = 0
        while True:
            try:
                guess_no = int(input("Enter your number: "))
                attempt += 1
                if guess_no > secret_number:
                    print("Too high")
                elif guess_no < secret_number:
                    print("Too low")
                else:
                    print(f"Correct in {attempt} attempts")
                    break
            except ValueError:
                print("Please enter a valid integer")
        ```

        What not to assume
        - No tests or CI — do not add heavy infra without confirmation from the repo owner.
        - No external services or third-party dependencies beyond the Python standard library.

        If anything is unclear or you want a starter fix PR (or tests/linting added), tell me which area to expand.
