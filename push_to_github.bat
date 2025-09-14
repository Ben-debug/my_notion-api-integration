@echo off
echo 推送代码到GitHub
echo.

set /p username="Ben-debug"
set /p repository="Ben-debug/my_notion_api_20250903"

echo.
echo 正在设置远程仓库...
git remote add origin https://github.com/%username%/%repository%.git

echo.
echo 正在设置主分支...
git branch -M main

echo.
echo 正在推送代码到GitHub...
git push -u origin main

echo.
echo 推送完成！
pause