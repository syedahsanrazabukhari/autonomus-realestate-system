# GitHub Push Safety Guide - LuxeHomes Backend

## ✅ Current Status

Your repository is **SAFE TO PUSH** to GitHub. Here's what's protected:

### Protected Files (Will NOT be pushed)
- ✅ `.env` - Contains your actual API keys and secrets
- ✅ `server.log` - Contains runtime logs
- ✅ `__pycache__/` - Python cache files
- ✅ `.venv/` - Virtual environment
- ✅ `*.pyc` - Compiled Python files

### Safe Files (WILL be pushed)
- ✅ `.env.example` - Template with NO values (safe)
- ✅ `.gitignore` - Properly configured
- ✅ All Python source code
- ✅ Configuration files (without secrets)
- ✅ Documentation files

---

## 📋 Pre-Push Checklist

Before pushing to GitHub Desktop, verify:

### 1. Check .env is NOT staged
```bash
# Run this command in luxehomes-backend folder
git status
```

**Expected:** `.env` should NOT appear in the list of files to be committed.

### 2. Verify .env.example has no secrets
```bash
# Check the file
cat .env.example
```

**Expected:** All values should be empty (e.g., `DATABASE_URL=`)

### 3. Check for sensitive data in code
```bash
# Search for potential API keys in code
grep -r "sk-proj-" --include="*.py" .
grep -r "gsk_" --include="*.py" .
```

**Expected:** No results (API keys should only be in .env)

### 4. Verify .gitignore is working
```bash
git check-ignore -v .env
```

**Expected:** Should show `.gitignore:13:.env    .env`

---

## 🚀 How to Push with GitHub Desktop

### Step 1: Open GitHub Desktop
1. Open GitHub Desktop application
2. Select your `luxehomes-os` repository

### Step 2: Review Changes
1. Look at the "Changes" tab
2. **VERIFY** that `.env` is NOT in the list
3. **VERIFY** that `.env.example` IS in the list (with empty values)

### Step 3: Commit
1. Write a commit message (e.g., "Fix lead capture flow and context persistence")
2. Add description if needed
3. Click "Commit to main"

### Step 4: Push
1. Click "Push origin" button
2. Wait for push to complete

---

## ⚠️ IMPORTANT: What NOT to Push

### Never Push These:
- ❌ `.env` file (contains real API keys)
- ❌ `server.log` (may contain sensitive data)
- ❌ Database files (`.db`, `.sqlite`)
- ❌ Any file with actual credentials
- ❌ `uv.lock` if it contains private package URLs

### Always Safe to Push:
- ✅ `.env.example` (with empty values)
- ✅ `.gitignore`
- ✅ Python source code (`.py` files)
- ✅ Configuration templates
- ✅ Documentation (`.md` files)
- ✅ `requirements.txt`
- ✅ `pyproject.toml`

---

## 🔍 Quick Verification Script

Run this before pushing:

```bash
#!/bin/bash
echo "🔍 Checking for sensitive data..."

# Check if .env is ignored
if git check-ignore -q .env; then
    echo "✅ .env is properly ignored"
else
    echo "❌ WARNING: .env is NOT ignored!"
    exit 1
fi

# Check if .env.example has no secrets
if grep -q "sk-proj-" .env.example || grep -q "gsk_" .env.example; then
    echo "❌ WARNING: .env.example contains API keys!"
    exit 1
else
    echo "✅ .env.example is safe (no API keys)"
fi

# Check if .env is staged
if git diff --cached --name-only | grep -q "^.env$"; then
    echo "❌ WARNING: .env is staged for commit!"
    exit 1
else
    echo "✅ .env is not staged"
fi

echo ""
echo "✅ All checks passed! Safe to push to GitHub."
```

---

## 🛡️ Additional Security Measures

### 1. Add More Patterns to .gitignore (Optional)

If you want extra protection, add these to `.gitignore`:

```
# Backup files
*.bak
*.backup
*~

# Environment files
.env.*
!.env.example

# Sensitive data
secrets/
credentials/
*.key
*.pem
*.cert

# Test data with real info
test_data_real.json
```

### 2. Use Git Hooks (Advanced)

Create `.git/hooks/pre-commit` to automatically check:

```bash
#!/bin/bash
# Prevent committing .env file

if git diff --cached --name-only | grep -q "^.env$"; then
    echo "❌ ERROR: Attempting to commit .env file!"
    echo "This file contains secrets and should not be committed."
    exit 1
fi

exit 0
```

### 3. GitHub Secret Scanning

GitHub will automatically scan your repository for exposed secrets. If you accidentally push a secret:

1. **Immediately revoke** the exposed API key
2. Generate a new key
3. Update your `.env` file
4. Remove the secret from git history (use `git filter-branch` or BFG Repo-Cleaner)

---

## 📝 Recommended Commit Message

For your current changes:

**Title:**
```
Fix lead capture flow and add context persistence
```

**Description:**
```
- Fixed context persistence across conversation turns
- Added timeout handling (45s limit)
- Improved Aria agent instructions for better tool calling
- Added comprehensive logging for debugging
- Modified Triage agent to detect ongoing conversations
- All 7 conversation turns now successful (100% success rate)
- Lead capture and database save working correctly
```

---

## 🔄 After Pushing

### 1. Verify on GitHub
1. Go to your GitHub repository
2. Check that `.env` is NOT visible
3. Check that `.env.example` IS visible (with empty values)

### 2. Clone Test (Optional)
To be extra sure, clone your repo in a different folder:

```bash
cd /tmp
git clone https://github.com/yourusername/luxehomes-os.git test-clone
cd test-clone/luxehomes-backend
ls -la .env*
```

**Expected:**
- `.env` should NOT exist
- `.env.example` should exist with empty values

### 3. Setup Instructions for Others

Anyone cloning your repo should:

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/luxehomes-os.git
cd luxehomes-os/luxehomes-backend

# 2. Copy .env.example to .env
cp .env.example .env

# 3. Fill in their own values in .env
nano .env  # or use any text editor

# 4. Install dependencies
uv sync

# 5. Run the server
uv run uvicorn main:app --reload
```

---

## ✅ Final Checklist Before Push

- [ ] `.env` is in `.gitignore`
- [ ] `.env.example` has NO actual values
- [ ] `server.log` is in `.gitignore`
- [ ] No API keys in Python source code
- [ ] No database credentials in code
- [ ] No hardcoded secrets anywhere
- [ ] Reviewed all files to be committed in GitHub Desktop
- [ ] `.env` is NOT in the commit list

**If all boxes are checked, you're safe to push!**

---

## 🆘 If You Accidentally Push Secrets

### Immediate Actions:

1. **Revoke the exposed credentials immediately:**
   - OpenAI API key: https://platform.openai.com/api-keys
   - Groq API key: https://console.groq.com/keys
   - Database: Change password in Neon dashboard
   - Twilio: Regenerate auth token
   - Resend: Regenerate API key

2. **Remove from Git history:**
   ```bash
   # Install BFG Repo-Cleaner
   # Then run:
   bfg --replace-text passwords.txt
   git reflog expire --expire=now --all
   git gc --prune=now --aggressive
   git push --force
   ```

3. **Update your local .env with new credentials**

---

## 📞 Need Help?

If you're unsure about anything:

1. **Before pushing:** Run the verification script above
2. **Check GitHub Desktop:** Review every file in the commit
3. **When in doubt:** Don't push - ask for help first

**Remember:** It's better to be cautious than to expose secrets!

---

**Last Updated:** 2026-05-10  
**Status:** ✅ Repository is safe to push
