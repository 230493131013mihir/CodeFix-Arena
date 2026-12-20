# CodeFix Arena

A beginner-to-intermediate Java + Python debugging and GitHub contribution challenge.

## Scenario
You are contributing to a small student utility project that contains intentional bugs.
Your job is to investigate an assigned GitHub Issue, reproduce the problem, fix it,
add or update tests, and submit a Pull Request.

## Project structure
- `java/` - Java utility programs
- `python/` - Python utility programs
- `tests/python/` - Python tests (some are expected to fail initially)
- `docs/` - contribution and bug-report guidance

## Requirements
- Java 17 or later
- Python 3.10 or later
- Git
- GitHub account

## Run Python examples
From the repository root:
```bash
python3 python/calculator/calculator.py
python3 python/student/student_result.py
python3 -m unittest discover -s tests/python -v
```

## Run Java examples
Compile and run an individual file from the repository root, for example:
```bash
javac java/calculator/Calculator.java
java -cp java/calculator Calculator
```

Some programs intentionally produce incorrect results or fail on edge cases. This is
expected. Do not simply rewrite everything: fix the assigned issue with a focused change.

## Contribution workflow
1. Fork this repository.
2. Clone your fork.
3. Add this original repository as `upstream`.
4. Create a branch for your assigned issue.
5. Reproduce and fix the bug.
6. Add/update tests and run them.
7. Commit and push to your fork.
8. Open a Pull Request against the original repository's `main` branch.

See [CONTRIBUTING.md](CONTRIBUTING.md).
