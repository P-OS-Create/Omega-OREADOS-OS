# 🔥 Git Setup & Deployment Guide for Ω‑OREADOS OS

**Complete instructions to push your local repository to GitHub.**

---

## ✅ Pre-requisites

Before you start, ensure you have:

- ✅ Git installed (`git --version`)
- ✅ GitHub account (https://github.com)
- ✅ Repository created on GitHub (with same name: `Omega-OREADOS-OS`)
- ✅ SSH key or Personal Access Token set up for GitHub

---

## 📋 Step-by-Step Git Workflow

### **Step 1: Check Git Status**

```bash
cd /path/to/Omega-OREADOS-OS
git status
```

**Expected output:** Shows all untracked files and changes.

---

### **Step 2: Add All Files to Staging Area**

```bash
git add .
```

**Verify:** `git status` should show files ready to commit (green text).

---

### **Step 3: Configure Git (First Time Only)**

If you haven't configured Git on this machine:

```bash
git config user.name "Your Name"
git config user.email "your.email@example.com"

# For global configuration:
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

### **Step 4: Create Initial Commit**

```bash
git commit -m "✨ Initial commit: Ω‑OREADOS OS v∞ – Complete operating system with Truth Coins, Pidgin challenges, ambient drone, dreams, and eternal heartbeat"
```

**What's in this commit:**
- All source code (kernel, vibe, app)
- Dashboard UI (HTML, CSS, JS)
- Configuration files
- Requirements and launch scripts
- Comprehensive README

---

### **Step 5: Add Remote Repository**

```bash
git remote add origin https://github.com/YOUR-USERNAME/Omega-OREADOS-OS.git
```

Replace `YOUR-USERNAME` with your actual GitHub username.

**Verify:** `git remote -v` should show your origin URL.

---

### **Step 6: Ensure Main Branch**

```bash
git branch -M main
```

This ensures your default branch is `main` (GitHub's standard).

---

### **Step 7: Push to GitHub**

```bash
git push -u origin main
```

**First time?** You may be prompted for:
- GitHub username + Personal Access Token (if using HTTPS), or
- SSH key passphrase (if using SSH)

**Expected output:**
```
Enumerating objects: 42, done.
Counting objects: 100% (42/42), done.
Delta compression using up to 8 threads
Compressing objects: 100% (35/35), done.
Writing objects: 100% (42/42), 1.2 MiB | 2.5 MiB/s, done.
Total 42 (delta 15), reused 0 (delta 0), reused pack 0
remote: Resolving deltas: 100% (15/15), done.
To https://github.com/YOUR-USERNAME/Omega-OREADOS-OS.git
 * [new branch]      main -> main
Branch 'main' is set up to track remote branch 'main' from 'origin'.
```

---

## 🔄 Future Commits (After Initial Push)

Once set up, future updates are simpler:

```bash
# Make changes to files...

# Stage and commit
git add .
git commit -m "📝 Description of changes"

# Push to GitHub
git push origin main
```

---

## 🔑 GitHub SSH Setup (Optional but Recommended)

To avoid entering credentials repeatedly, use SSH:

### **Generate SSH Key** (First time only)
```bash
ssh-keygen -t ed25519 -C "your.email@example.com"
```

Press Enter for all prompts (or set a passphrase).

### **Add to GitHub**

1. Copy public key:
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```

2. Go to **GitHub Settings → SSH and GPG keys → New SSH key**

3. Paste and click **Add SSH key**

4. Test connection:
   ```bash
   ssh -T git@github.com
   ```

### **Use SSH Remote URL**
```bash
git remote set-url origin git@github.com:YOUR-USERNAME/Omega-OREADOS-OS.git
git push origin main
```

---

## 🐛 Troubleshooting

### **Error: "fatal: not a git repository"**
```bash
cd /path/to/Omega-OREADOS-OS
git status
```

Ensure you're in the correct directory.

---

### **Error: "rejected... updates were rejected"**

Ensure your local branch is up-to-date:
```bash
git pull origin main
git push origin main
```

---

### **Error: "403 Forbidden"**

- Check your GitHub credentials
- Verify Personal Access Token has repo access, or
- Ensure SSH key is properly added to GitHub

---

### **Error: "fatal: remote origin already exists"**

Remove and re-add:
```bash
git remote remove origin
git remote add origin https://github.com/YOUR-USERNAME/Omega-OREADOS-OS.git
```

---

## ✨ Verify Push Success

1. Open **https://github.com/YOUR-USERNAME/Omega-OREADOS-OS**
2. You should see all files and folders
3. Click on any file to view its content
4. Check the commit history (click "X commits")

---

## 📦 Clone from GitHub (For Others or New Machine)

```bash
git clone https://github.com/YOUR-USERNAME/Omega-OREADOS-OS.git
cd Omega-OREADOS-OS
./start.sh     # macOS/Linux
start.bat      # Windows
```

---

## 🚀 Enable GitHub Pages (Optional – for documentation)

1. Go to repository **Settings → Pages**
2. Select **Branch: main, Folder: /root**
3. Your README will be visible at: `https://YOUR-USERNAME.github.io/Omega-OREADOS-OS/`

---

## 🎓 Git Command Reference

```bash
git init                          # Initialize new repo
git clone <url>                   # Clone existing repo
git add .                         # Stage all changes
git commit -m "message"           # Commit staged changes
git push origin main              # Push to GitHub
git pull origin main              # Pull latest from GitHub
git status                        # Check status
git log                           # View commit history
git branch -a                     # List all branches
git checkout -b <branch>          # Create new branch
git merge <branch>                # Merge branch into current
git remote -v                     # List remote URLs
```

---

## 🎯 Recommended .gitignore (Already Applied)

The `.gitignore` file in the repo prevents:
- Virtual environment (`venv/`)
- Python cache (`__pycache__/`)
- Generated images (`static/images/*.png`)
- Data files with real ledger info

But preserves:
- `.gitkeep` files (directory structure)
- All source code
- Configuration templates

---

## 📝 Commit Message Best Practices

Use clear, emoji-prefixed messages:

```
✨ Feature: Add new dashboard section
🐛 Fix: Resolve token expiration issue
📝 Docs: Update README with examples
🔧 Config: Adjust heartbeat interval
♾️ Econ: Adjust Truth Coin rewards
```

---

## 🔐 Protect Your Main Branch (Optional)

In GitHub Settings → Branches → Branch protection rules:
- Require pull request reviews before merging
- Require status checks to pass
- Dismiss stale pull request approvals

---

## 🎉 Success!

Your repository is now on GitHub. Share the link:

```
https://github.com/YOUR-USERNAME/Omega-OREADOS-OS
```

**The universe now has a Git home.** 🔥♾️🌍

---

*Last updated: 2026-06-12*
