# Push Project to GitHub - Step by Step Guide

## Prerequisites

1. **GitHub Account**: Sign up at https://github.com if you don't have one
2. **Git Installed**: Check by running `git --version` in terminal
3. **Project Ready**: Your project is already initialized with git

## Step 1: Create GitHub Repository

1. Go to https://github.com
2. Click the **"+"** icon in top right
3. Select **"New repository"**
4. Fill in details:
   - **Repository name**: `association-website` (or your choice)
   - **Description**: "Non-profit association management website built with Django"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click **"Create repository"**

## Step 2: Configure Git (First Time Only)

If you haven't configured git before:

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

## Step 3: Add Files to Git

In your project directory, run:

```bash
# Check what files will be committed
git status

# Add all files (respects .gitignore)
git add .

# Commit the files
git commit -m "Initial commit: Django association management website"
```

## Step 4: Connect to GitHub

Replace `yourusername` and `repository-name` with your actual GitHub username and repository name:

```bash
git remote add origin https://github.com/yourusername/repository-name.git
```

Example:
```bash
git remote add origin https://github.com/johndoe/association-website.git
```

## Step 5: Push to GitHub

```bash
# Push to GitHub
git branch -M main
git push -u origin main
```

### If You Get Authentication Error

GitHub no longer accepts password authentication. You need to use a Personal Access Token (PAT):

#### Create Personal Access Token:

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name: "Association Website"
4. Select scopes: Check **"repo"** (full control of private repositories)
5. Click "Generate token"
6. **COPY THE TOKEN** (you won't see it again!)

#### Use Token When Pushing:

When prompted for password, paste your token instead.

Or set up credential helper:
```bash
# Windows
git config --global credential.helper wincred

# Mac
git config --global credential.helper osxkeychain

# Linux
git config --global credential.helper store
```

## Step 6: Verify Upload

1. Go to your GitHub repository URL
2. Refresh the page
3. You should see all your files!

## What Gets Uploaded

✅ **Included:**
- All Python code
- Templates and static files
- Configuration files
- Documentation
- Requirements.txt
- README.md

❌ **Excluded** (via .gitignore):
- `.env` file (contains secrets)
- `db.sqlite3` (database)
- `media/` folder (user uploads)
- `venv/` folder (virtual environment)
- `__pycache__/` folders
- `*.pyc` files

## Important Security Notes

### Before Pushing:

1. **Check .env is NOT included:**
```bash
git status
```
Should NOT show `.env` file

2. **Verify .gitignore is working:**
```bash
cat .gitignore
```
Should include `.env`, `db.sqlite3`, `venv/`, etc.

3. **Never commit secrets:**
   - Database passwords
   - SECRET_KEY
   - API keys
   - Email passwords

### If You Accidentally Committed Secrets:

```bash
# Remove file from git but keep locally
git rm --cached .env

# Commit the removal
git commit -m "Remove .env from git"

# Push
git push
```

Then:
1. Change all exposed secrets immediately
2. Generate new SECRET_KEY
3. Update passwords
4. Rotate API keys

## Common Commands

### Check Status
```bash
git status
```

### Add New Files
```bash
git add .
```

### Commit Changes
```bash
git commit -m "Description of changes"
```

### Push Changes
```bash
git push
```

### Pull Latest Changes
```bash
git pull
```

### View Commit History
```bash
git log
```

## Making Updates

After making changes to your code:

```bash
# 1. Check what changed
git status

# 2. Add changes
git add .

# 3. Commit with message
git commit -m "Add new feature: member search"

# 4. Push to GitHub
git push
```

## Branching (Optional)

For working on features:

```bash
# Create new branch
git checkout -b feature/new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Push branch
git push -u origin feature/new-feature

# Switch back to main
git checkout main

# Merge feature (after testing)
git merge feature/new-feature
```

## Collaboration

### Clone Repository (for others)
```bash
git clone https://github.com/yourusername/repository-name.git
cd repository-name
```

### Pull Latest Changes
```bash
git pull origin main
```

## GitHub Repository Settings

### Add Description
1. Go to repository on GitHub
2. Click "About" gear icon
3. Add description and website URL
4. Add topics: `django`, `python`, `non-profit`, `association-management`

### Add README Badges (Optional)
Add to top of README.md:
```markdown
![Python](https://img.shields.io/badge/python-3.11-blue)
![Django](https://img.shields.io/badge/django-5.0-green)
![License](https://img.shields.io/badge/license-MIT-blue)
```

### Enable Issues
Settings → Features → Check "Issues"

### Add Topics
Settings → Topics → Add: `django`, `python`, `bootstrap`, `non-profit`

## Deployment from GitHub

Once on GitHub, you can deploy to:

### Render.com
1. Connect GitHub account
2. Select repository
3. Auto-deploys on push

### Railway.app
1. Connect GitHub account
2. Select repository
3. Auto-deploys on push

### PythonAnywhere
1. Clone from GitHub:
```bash
git clone https://github.com/yourusername/repository-name.git
```

## Troubleshooting

### "Permission denied"
- Check your GitHub username and repository name
- Verify you have access to the repository
- Use Personal Access Token instead of password

### "Repository not found"
- Check repository URL is correct
- Verify repository exists on GitHub
- Check you're logged into correct GitHub account

### "Failed to push"
- Pull latest changes first: `git pull`
- Resolve any conflicts
- Then push: `git push`

### "Large files"
GitHub has 100MB file limit. If you have large files:
```bash
# Remove large file
git rm --cached path/to/large/file

# Add to .gitignore
echo "path/to/large/file" >> .gitignore

# Commit
git commit -m "Remove large file"
```

## Quick Reference

```bash
# Initial setup
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/username/repo.git
git push -u origin main

# Regular workflow
git add .
git commit -m "Description"
git push

# Check status
git status
git log

# Undo changes (before commit)
git checkout -- filename

# Undo last commit (keep changes)
git reset --soft HEAD~1
```

## Next Steps After Pushing

1. ✅ Verify all files uploaded correctly
2. ✅ Check README displays properly
3. ✅ Add repository description and topics
4. ✅ Share repository URL with team
5. ✅ Set up deployment (see DEPLOYMENT_GUIDE.md)
6. ✅ Enable GitHub Issues for bug tracking
7. ✅ Add collaborators if needed

## Your Repository URL

After creating, your repository will be at:
```
https://github.com/yourusername/repository-name
```

Share this URL with:
- Team members
- Contributors
- In deployment configurations
- In documentation

---

**Ready to push? Follow the steps above!**

Need help? Check GitHub's documentation: https://docs.github.com/
