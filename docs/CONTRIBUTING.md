# 贡献指南

欢迎为 DocGen AI 贡献代码！🎉

## 🚀 快速开始

### 1. Fork 项目

```bash
# 在 GitHub 上 Fork 本项目
# 然后克隆到你的本地
git clone https://github.com/YOUR_USERNAME/docgen-ai.git
cd docgen-ai
```

### 2. 设置开发环境

```bash
# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 安装开发依赖
pip install -e ".[dev]"
```

### 3. 创建分支

```bash
# 创建特性分支
git checkout -b feature/amazing-feature
```

## 📝 开发规范

### 代码风格

- 遵循 PEP 8 (Python)
- 使用 Black 格式化代码
- 使用 Flake8 检查代码质量
- 使用 MyPy 进行类型检查

```bash
# 格式化代码
black src/ tests/

# 检查代码
flake8 src/ tests/

# 类型检查
mypy src/
```

### 提交信息

遵循 Conventional Commits 规范：

```
feat: 添加新功能
fix: 修复 bug
docs: 更新文档
style: 代码格式调整
refactor: 代码重构
test: 添加测试
chore: 构建/工具相关
```

示例：
```bash
git commit -m "feat: 添加 TypeScript 解析支持"
```

## 🧪 测试

```bash
# 运行所有测试
pytest

# 运行测试并查看覆盖率
pytest --cov=src tests/

# 运行特定测试
pytest tests/test_parser.py
```

## 📤 提交 PR

1. 确保所有测试通过
2. 更新相关文档
3. 在 GitHub 创建 Pull Request
4. 描述你的更改和原因

## 💡 想法和建议

有想法但不知道从哪里开始？查看 [Issues](https://github.com/your-username/docgen-ai/issues) 页面：

- `good first issue` - 适合新手
- `help wanted` - 需要帮助
- `enhancement` - 功能增强

## 📞 联系方式

- GitHub Issues: [提问和讨论](https://github.com/your-username/docgen-ai/issues)
- Email: your-email@example.com

---

感谢你的贡献！🙏
