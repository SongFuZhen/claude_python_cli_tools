# TODO_connect_github

## 待办事宜和配置指引

### 状态概览
- **主要任务**：✅ 已完成 - Python CLI项目已成功连接到GitHub仓库
- **当前状态**：✅ 项目已具备完整的Git版本控制和远程协作能力
- **待办事项**：以下列出了建议的后续步骤和可选配置

### 必做事项（强烈建议）

#### 1. Git版本升级
**优先级**：高  
**描述**：当前Git版本为2.6.3.windows.1，较旧版本缺少一些现代功能  
**操作指引**：
```bash
# 下载最新Git for Windows
# 访问：https://git-scm.com/download/win
# 安装后验证版本
git --version
```
**预期结果**：Git版本升级到2.40+，支持更多现代功能

#### 2. GitHub仓库配置检查
**优先级**：中  
**描述**：验证远程仓库的基础配置  
**操作指引**：
1. 访问 https://github.com/SongFuZhen/claude_python_cli_tools
2. 检查仓库可见性（公开/私有）
3. 验证README.md显示正常
4. 确认文件结构完整
**预期结果**：仓库可公开访问，文件结构完整

#### 3. 敏感信息复查
**优先级**：高  
**描述**：确保没有敏感信息被意外提交  
**操作指引**：
```bash
# 检查Git历史中的敏感信息
git log --all --full-history -- "**/.env"
git log --all --full-history -- "**/secret*"
git log --all --full-history -- "**/key*"
git log --all --full-history -- "**/password*"
git log --all --full-history -- "**/token*"
```
**预期结果**：确认没有敏感信息在版本历史中

### 推荐配置（提升开发体验）

#### 4. Git hooks配置
**优先级**：中  
**描述**：配置pre-commit hooks自动检查代码质量  
**操作指引**：
```bash
# 安装pre-commit（如果尚未安装）
pip install pre-commit

# 初始化pre-commit配置
pre-commit install

# 创建.pre-commit-config.yaml文件
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-ast
      - id: check-json
      - id: check-toml
      - id: check-merge-conflict
  
  - repo: https://github.com/psf/black
    rev: 23.1.0
    hooks:
      - id: black
  
  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort
  
  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
        args: [--max-line-length=88, --extend-ignore=E203,W503]
EOF

# 运行一次全检查
pre-commit run --all-files
```
**预期结果**：提交前自动代码格式化，保持代码风格一致

#### 5. GitHub分支保护规则
**优先级**：中  
**描述**：保护main分支，防止直接推送  
**操作指引**：
1. 访问仓库Settings → Branches
2. 点击"Add branch protection rule"
3. 规则名称：main
4. 启用选项：
   - ✅ Require pull request reviews before merging
   - ✅ Require status checks to pass before merging
   - ✅ Require conversation resolution before merging
   - ✅ Include administrators
5. 点击"Create"保存
**预期结果**：main分支受保护，必须通过PR合并

#### 6. GitHub Issues模板
**优先级**：低  
**描述**：标准化问题报告格式  
**操作指引**：
```bash
# 创建ISSUE_TEMPLATE目录
mkdir -p .github/ISSUE_TEMPLATE

# 创建Bug报告模板
cat > .github/ISSUE_TEMPLATE/bug_report.md << 'EOF'
---
name: Bug报告
about: 报告项目中的错误或问题
title: '[BUG] '
labels: bug
assignees: ''

---

## 问题描述
清晰简洁地描述问题

## 重现步骤
1. 步骤1...
2. 步骤2...
3. 步骤3...

## 期望行为
描述你期望发生的事情

## 实际行为
描述实际发生的事情

## 截图
如有必要，添加截图

## 环境信息
- 操作系统: [例如 Windows 10]
- Python版本: [例如 3.11.0]
- 项目版本: [例如 0.1.0]

## 附加信息
任何其他相关信息
EOF

# 创建功能请求模板
cat > .github/ISSUE_TEMPLATE/feature_request.md << 'EOF'
---
name: 功能请求
about: 为项目提出新功能建议
title: '[FEATURE] '
labels: enhancement
assignees: ''

---

## 问题描述
当前缺少什么功能？为什么需要这个功能？

## 建议的解决方案
描述你希望如何实现这个功能

## 替代方案
考虑过哪些替代方案？

## 附加信息
任何其他相关信息或截图
EOF
```
**预期结果**：标准化的问题报告流程

### 进阶配置（可选）

#### 7. GitHub Actions CI/CD
**优先级**：低  
**描述**：自动化测试和部署  
**操作指引**：
```bash
# 创建GitHub Actions工作流目录
mkdir -p .github/workflows

# 创建测试工作流
cat > .github/workflows/test.yml << 'EOF'
name: Tests

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.11, 3.12]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install Poetry
      run: pip install poetry
    
    - name: Install dependencies
      run: poetry install
    
    - name: Run tests with pytest
      run: poetry run pytest tests/ -v --cov=src --cov-report=xml
    
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
        fail_ci_if_error: true
EOF
```
**预期结果**：每次推送自动运行测试，确保代码质量

#### 8. Codecov集成
**优先级**：低  
**描述**：代码覆盖率报告  
**操作指引**：
1. 访问 https://codecov.io/
2. 使用GitHub账号登录
3. 添加claude_python_cli_tools仓库
4. 获取上传令牌（可选）
5. 在GitHub仓库Secrets中添加CODECOV_TOKEN
**预期结果**：可视化代码覆盖率报告

#### 9. 发布到PyPI
**优先级**：低  
**描述**：通过Poetry发布包到PyPI  
**操作指引**：
```bash
# 配置Poetry发布（需要PyPI账号）
poetry config pypi-token.pypi your-token-here

# 构建包
poetry build

# 发布到PyPI
poetry publish

# 或配置自动发布到TestPyPI
# 在pyproject.toml中添加发布配置
```
**预期结果**：项目可作为Python包安装

### 故障排除指南

#### 常见问题及解决方案

##### Q1: Git推送失败，提示权限不足
**可能原因**：SSH密钥权限问题或远程仓库权限不足  
**解决方案**：
```bash
# 测试SSH连接
ssh -T git@github.com

# 如果失败，重新生成SSH密钥
ssh-keygen -t ed25519 -C "evil_song@126.com"

# 将公钥添加到GitHub
cat ~/.ssh/id_ed25519.pub
# 复制到 GitHub Settings → SSH and GPG keys → New SSH key
```

##### Q2: 拉取远程更改时冲突
**可能原因**：本地和远程都有更改  
**解决方案**：
```bash
# 保存本地更改
git stash

# 拉取远程更改
git pull origin main

# 恢复本地更改
git stash pop

# 解决冲突后提交
git add .
git commit -m "fix: resolve merge conflicts"
```

##### Q3: 误提交了敏感文件
**解决方案**：
```bash
# 从Git历史中完全删除文件
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch path/to/sensitive/file" \
  --prune-empty --tag-name-filter cat -- --all

# 强制推送到远程（慎用）
git push origin --force --all
```

##### Q4: 需要回退到某个提交
**解决方案**：
```bash
# 查看提交历史
git log --oneline

# 回退到特定提交（保留更改）
git reset --soft <commit-hash>

# 或回退并丢弃更改
git reset --hard <commit-hash>
```

### 日常Git工作流指南

#### 基础工作流
```bash
# 1. 开始新功能
git checkout -b feature/your-feature-name

# 2. 开发并提交
git add .
git commit -m "feat: add your feature"

# 3. 同步主分支
git checkout main
git pull origin main
git checkout feature/your-feature-name
git rebase main

# 4. 推送到远程
git push -u origin feature/your-feature-name

# 5. 创建Pull Request
# 访问GitHub仓库，点击"Compare & pull request"
```

#### 提交信息规范
- **feat**: 新功能
- **fix**: 修复bug  
- **docs**: 文档更新
- **style**: 代码格式调整（不影响功能）
- **refactor**: 代码重构
- **test**: 测试相关
- **chore**: 构建过程或辅助工具变动

#### 分支命名规范
- `main`: 主分支，稳定版本
- `feature/*`: 新功能开发
- `bugfix/*`: bug修复
- `hotfix/*`: 紧急修复
- `release/*`: 发布准备

### 紧急联系人/资源

#### GitHub支持
- **官方文档**: https://docs.github.com/
- **SSH连接问题**: https://docs.github.com/en/authentication/connecting-to-github-with-ssh
- **权限问题**: 检查仓库Settings → Collaborators

#### Git学习资源
- **Pro Git书籍**: https://git-scm.com/book/
- **GitHub Learning Lab**: https://lab.github.com/
- **交互式学习**: https://learngitbranching.js.org/

#### 项目相关
- **Python CLI文档**: 查看项目README.md
- **Poetry文档**: https://python-poetry.org/docs/
- **测试指南**: 查看tests/目录下的示例

### 下一步行动建议

#### 立即行动（今天）
1. ✅ 验证仓库访问：https://github.com/SongFuZhen/claude_python_cli_tools
2. ✅ 运行 `git status` 确认工作区干净
3. ✅ 运行 `git log --oneline` 查看提交历史

#### 短期计划（本周）
1. 🔄 考虑升级Git版本
2. 🔄 复查.gitignore规则，确保无敏感信息
3. 🔄 尝试创建第一个feature分支进行开发测试

#### 中期计划（本月）
1. 🔄 配置pre-commit hooks（推荐）
2. 🔄 考虑设置分支保护规则
3. 🔄 开始使用PR流程进行协作

---
**文档状态**：更新至2026-04-13  
**最后验证**：所有核心功能已实现，项目可正常使用  
**支持需求**：如有问题，可参考本文档或创建GitHub Issue