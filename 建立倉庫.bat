@echo off
cd /d "%~dp0"
echo ============================================
echo  STEP 1 (first time only)
echo  Create PRIVATE GitHub repo: hybrid-battery-check
echo ============================================
echo.
if not exist ".git" git init -b main
git config user.name >nul 2>&1 || git config user.name "shirokozzz-creator"
git config user.email >nul 2>&1 || git config user.email "shirokozzz-creator@users.noreply.github.com"
git add -A
git commit -q -m "first version"
git remote get-url origin >nul 2>&1 && goto PUSH
gh repo view hybrid-battery-check >nul 2>&1 && goto LINK
gh repo create hybrid-battery-check --private --source=. --remote=origin --push
goto CHECK
:LINK
for /f %%u in ('gh api user --jq .login') do set GHUSER=%%u
git remote add origin https://github.com/%GHUSER%/hybrid-battery-check.git
:PUSH
git push -u origin main
:CHECK
if errorlevel 1 (
  echo.
  echo [FAILED] Please send a screenshot of this window to Claude.
) else (
  echo.
  echo [OK] Uploaded to GitHub.
  echo Next: open https://share.streamlit.io  - Create app
  echo       repo: hybrid-battery-check   branch: main   file: app.py   - Deploy
)
echo.
pause
