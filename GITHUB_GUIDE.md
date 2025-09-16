# GitHub仓库创建和推送指南

## 第一步：在GitHub上创建新仓库

1. 登录到您的GitHub账户
2. 点击右上角的"+"号，选择"New repository"
3. 输入仓库名称，例如：`notion-api-integration`
4. 选择仓库的可见性（Public或Private）
5. **重要**：不要勾选任何初始化选项（不要初始化README、.gitignore或license）
6. 点击"Create repository"

## 第二步：推送代码到新创建的仓库

创建仓库后，按照以下步骤操作：

### 方法一：使用HTTPS（推荐给初学者）

1. 复制新创建仓库页面上的HTTPS URL，通常格式为：
   ```
   https://github.com/your-username/your-repo-name.git
   ```

2. 在终端中运行以下命令（请将URL替换为您实际的仓库URL）：
   ```bash
   cd "c:\Users\huang\Documents\My VSCode Workspace\notion_intergration_20250903"
   git remote set-url origin https://github.com/your-username/your-repo-name.git
   git push -u origin main
   ```

### 方法二：使用SSH（推荐给有SSH经验的用户）

如果您已经配置了SSH密钥，可以使用SSH方式：

1. 复制新创建仓库页面上的SSH URL，通常格式为：
   ```
   git@github.com:your-username/your-repo-name.git
   ```

2. 在终端中运行以下命令（请将URL替换为您实际的仓库URL）：
   ```bash
   cd "c:\Users\huang\Documents\My VSCode Workspace\notion_intergration_20250903"
   git remote set-url origin git@github.com:your-username/your-repo-name.git
   git push -u origin main
   ```

## 故障排除

### 如果您看到"Authentication failed"错误：

1. 检查您的GitHub用户名和密码是否正确
2. 如果启用了2FA（双重认证），需要创建个人访问令牌(Personal Access Token)代替密码：
   - 访问GitHub Settings > Developer settings > Personal access tokens
   - 点击"Generate new token"
   - 选择适当的权限（repo权限通常足够）
   - 复制生成的令牌并在提示输入密码时使用它

### 如果您看到"Permission denied"错误：

1. 确保您是该仓库的所有者或具有写入权限
2. 检查仓库URL是否正确

## 验证推送成功

推送成功后，您可以访问您的GitHub仓库页面，应该能看到所有文件已经上传。

如果您需要进一步的帮助，请随时联系我。