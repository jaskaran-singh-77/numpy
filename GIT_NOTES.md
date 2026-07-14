# Git Notes — Simple Terms

---

## What is Git?

Git is a tool that tracks changes in your code over time.
Think of it like a save system in a game — you can go back to any previous save.

---

## The Basics

### Starting a repo
```bash
git init
```
This creates a new git repo in your current folder. Only run this **once** when starting fresh.
If a `.git` folder already exists, the repo is already initialized — don't run this again.

---

### Checking what changed
```bash
git status
```
Shows you:
- **Modified files** — files you changed but haven't saved to git yet
- **Staged files** — files ready to be committed
- **Untracked files** — new files git doesn't know about yet

---

### Staging files (picking what to save)
```bash
git add filename.py        # add one file
git add foldername/        # add a whole folder
git add .                  # add everything (be careful with this)
```
Staging = telling git "include this in my next save".

---

### Committing (actually saving)
```bash
git commit -m "your message here"
```
This creates a snapshot (save point) with a message describing what you did.

---

### Seeing your save history
```bash
git log --oneline -5
```
Shows the last 5 commits in a short format. Example output:
```
34972cf (HEAD -> jassi_jr_model_data, main) added model and dataset
ba2b669 (origin/main) Update README.md
```
- `HEAD` = where you currently are
- The text in brackets = which branches point to that commit

---

## Branches

A branch is like a parallel version of your project.
You can work on a feature without touching the main code.

```bash
git branch -a              # see all branches (local + remote)
git checkout branchname    # switch to a branch
git checkout -b newbranch  # create a new branch and switch to it
git branch -m newname      # rename your current branch
```

The branch with `*` next to it is the one you're currently on.

---

## origin — The Remote Variable

When you push code to GitHub, git needs to know the URL of your repo.
Instead of typing the full URL every time, you save it under a nickname.

**`origin` is just a variable (nickname) that stores your repo's URL.**

```bash
git remote -v              # see what URL origin points to
```

### First time setting it up:
```bash
git remote add origin https://github.com/username/repo.git
```
`add` = create the variable for the first time.

### Want to change the URL later:
```bash
git remote set-url origin https://github.com/username/other-repo.git
```
`set-url` = update the variable.

You could name it anything (`myrepo`, `github`, etc.) but **everyone uses `origin`** by convention — stick with it.

---

## Pushing (uploading to GitHub)

```bash
git push origin branchname
```
This means: "Push my branch to the repo saved in `origin`."

Example:
```bash
git push origin jassi_jr_model_data
```

---

## Moving commits to the right branch

### Situation: you committed to `main` by mistake

**Step 1** — Create the new branch from current state (it carries your commits):
```bash
git checkout -b correct-branch
```

**Step 2** — Move `main` back to where it was (undo your accidental commits):
```bash
git checkout main
git reset --hard <commit-hash>   # use the hash from git log before your mistake
```

**Step 3** — Go back to your branch:
```bash
git checkout correct-branch
```

### Situation: branch already exists, use cherry-pick

```bash
git log main --oneline -5        # find the commit hash you want to move
git checkout correct-branch
git cherry-pick <commit-hash>    # applies that commit onto your branch
```

---

## Quick Reference Cheat Sheet

| Command | What it does |
|---|---|
| `git init` | Start a new repo |
| `git status` | See what changed |
| `git add <file>` | Stage a file |
| `git commit -m "msg"` | Save a snapshot |
| `git log --oneline` | See commit history |
| `git branch -a` | List all branches |
| `git checkout <branch>` | Switch branch |
| `git checkout -b <branch>` | Create + switch branch |
| `git branch -m <newname>` | Rename current branch |
| `git push origin <branch>` | Upload branch to GitHub |
| `git remote -v` | See remote URL |
| `git remote add origin <url>` | Set remote URL (first time) |
| `git remote set-url origin <url>` | Change remote URL |
| `git reset --hard <hash>` | Undo commits (careful!) |
| `git cherry-pick <hash>` | Copy a commit to current branch |

---

## Key Things to Remember

1. **`origin`** is just a variable holding your GitHub repo URL
2. **`HEAD`** = where you are right now in the commit history
3. **Stage first, then commit** — `git add` then `git commit`
4. **`git add .`** adds everything — use specific file paths if you only want certain files
5. **`git reset --hard`** is destructive — it throws away changes, use carefully
6. Always check `git status` before committing so you know exactly what's going in
