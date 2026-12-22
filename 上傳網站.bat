@echo off
cd /d "%~dp0"
echo Upload website changes to GitHub (Streamlit updates by itself)
echo.
git add -A
git diff --cached --quiet && (
  echo No changes. Nothing to upload.
  echo.
  pause
  exit /b
)
git commit -q -m "update %date% %time%"
git push
if errorlevel 1 (
  echo.
  echo [FAILED] Please send a screenshot of this window to Claude.
) else (
  echo.
  echo [OK] Done. The website will update in 1-2 minutes.
)
echo.
pause
