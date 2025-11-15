# Git Setup Guide

## Initial Repository Setup

This guide shows how to initialize this project as a Git repository and push to GitHub/GitLab.

### 1. Configure Git (First Time Only)

```bash
# Set your name and email
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Verify configuration
git config --global --list
```

### 2. Initialize Repository

```bash
# Navigate to project directory
cd "C:\django internal\5. Simple Image Gallery"

# Initialize git repository
git init

# Add all files (respects .gitignore)
git add .

# Create first commit
git commit -m "Initial commit: Django Image Gallery with colorful UI"
```

### 3. Create GitHub Repository

1. Go to https://github.com/new
2. Create a new repository (e.g., "django-image-gallery")
3. **DO NOT** initialize with README, .gitignore, or license (we already have these)
4. Copy the repository URL

### 4. Push to GitHub

```bash
# Add remote repository
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Security Checklist

Before pushing to a public repository, verify:

- [ ] `.gitignore` is in place and includes:
  - `db.sqlite3`
  - `/media`
  - `.env`
  - `__pycache__/`
  - `*.pyc`

- [ ] `.env.example` exists (template for environment variables)
- [ ] No credentials in `README.md`
- [ ] No sensitive data in committed files

## Common Git Commands

```bash
# Check status
git status

# Add specific files
git add filename.py

# Add all changes
git add .

# Commit changes
git commit -m "Your commit message"

# Push to remote
git push

# Pull latest changes
git pull

# View commit history
git log --oneline

# Create a new branch
git checkout -b feature-name

# Switch branches
git checkout main
```

## .gitignore Protection

The `.gitignore` file prevents these from being committed:
- Database files (`db.sqlite3`)
- Media uploads (`/media`)
- Environment variables (`.env`)
- Python cache (`__pycache__/`, `*.pyc`)
- IDE files (`.vscode/`, `.idea/`)
- Virtual environments (`venv/`, `.venv/`)

## Environment Variables (.env)

Never commit `.env` files. Instead:
1. Use `.env.example` as a template
2. Each developer copies it to `.env`
3. Update `.env` with their local settings
4. `.env` is listed in `.gitignore`

## Collaborative Workflow

```bash
# Before starting work
git pull

# Create feature branch
git checkout -b add-new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Push feature branch
git push -u origin add-new-feature

# Create Pull Request on GitHub
# After review and merge, switch back to main
git checkout main
git pull
```

## Troubleshooting

### If you accidentally committed sensitive data:

```bash
# Remove file from git but keep locally
git rm --cached filename
git commit -m "Remove sensitive file"
git push

# For complete history removal (advanced)
# Use BFG Repo-Cleaner or git filter-branch
```

### If .gitignore isn't working:

```bash
# Clear git cache and re-add files
git rm -r --cached .
git add .
git commit -m "Fix .gitignore"
```
