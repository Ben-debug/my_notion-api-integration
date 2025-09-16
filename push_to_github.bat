@echo off
echo 推送代码到GitHub
echo.

echo 请先确保您已经在GitHub上创建了一个空仓库（不要初始化README、.gitignore或license）
echo 仓库创建完成后，请输入以下信息：
echo.

set /p username="请输入你的GitHub用户名: "
set /p repository="请输入仓库名称: "

echo.
echo 正在设置远程仓库...
git remote add origin https://github.com/%username%/%repository%.git

echo.
echo 正在设置主分支...
git branch -M main

echo.
echo 正在推送代码到GitHub...
echo 如果提示需要登录，请输入您的GitHub凭据
echo 如果启用了2FA，请使用个人访问令牌作为密码
git push -u origin main

if %errorlevel% neq 0 (
    echo.
    echo 推送失败，请检查以下几点：
    echo 1. 您是否已在GitHub上创建了仓库？
    echo 2. 用户名和仓库名是否正确？
    echo 3. 您是否有推送权限？
    echo 4. 网络连接是否正常？
    echo.
    echo 请参考项目目录中的 GITHUB_GUIDE.md 文件获取详细指导
    echo 或查看: https://docs.github.com/en/get-started/quickstart/create-a-repo
) else (
    echo.
    echo 推送完成！您可以访问 https://github.com/%username%/%repository% 查看您的仓库
)

echo.
pause