# Contributing

## Rules
- Work only on an issue assigned to you or approved by the maintainer.
- One focused issue per Pull Request.
- Do not push directly to the original repository.
- Do not change unrelated files.
- Add tests for the bug you fix.
- Explain the root cause and your verification steps in the Pull Request.

## Local setup
```bash
git clone https://github.com/YOUR-USERNAME/CodeFix-Arena.git
cd CodeFix-Arena
git remote add upstream https://github.com/MAINTAINER-USERNAME/CodeFix-Arena.git
git remote -v
```

## Branch naming
Use `fix/ISSUE-ID-short-description`, for example:
```bash
git switch -c fix/PY-01-calculator-zero
```

## Commit and push
```bash
git status
git add path/to/changed-file
git commit -m "Fix PY-01 division by zero"
git push -u origin fix/PY-01-calculator-zero
```

## Pull Request checklist
- [ ] I reproduced the issue before fixing it.
- [ ] I fixed only the assigned problem.
- [ ] I added or updated tests.
- [ ] I ran the relevant tests.
- [ ] I explained the root cause and solution.
- [ ] I linked the related issue (for example, `Closes #1`).
