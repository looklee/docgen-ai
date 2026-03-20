# DocGen AI 📝

> 从代码库自动生成高质量技术文档的 AI 工具

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Stars](https://img.shields.io/github/stars/looklee/docgen-ai)](https://github.com/looklee/docgen-ai/stargazers)

---

## ✨ 特性

- 🤖 **AI 驱动** - 基于 LLM 理解代码语义，生成"人话"文档
- 📚 **多格式支持** - README / API 文档 / 使用示例 / 架构说明
- 🔄 **持续同步** - 检测代码变更，自动提醒文档更新
- 🌍 **多语言** - 支持 Python/JavaScript/TypeScript/Go/Java 等
- 🎯 **智能提取** - 识别函数、类、接口、参数、返回值
- 📊 **质量评分** - 评估文档完整度和可读性

---

## 🚀 快速开始

### 安装

```bash
# 克隆项目
git clone https://github.com/looklee/docgen-ai.git
cd docgen-ai

# 安装依赖
pip install -r requirements.txt

# 配置 API Key
export OPENAI_API_KEY="your-api-key"
# 或使用其他模型
export DASHSCOPE_API_KEY="your-api-key"
```

### 基础使用

```bash
# 生成当前目录的文档
python -m src.docgen generate

# 指定项目路径
python -m src.docgen generate /path/to/your/project

# 生成特定类型的文档
python -m src.docgen generate --type readme
python -m src.docgen generate --type api
python -m src.docgen generate --type examples

# 检查文档与代码同步
python -m src.docgen check
```

### 配置文件

创建 `.docgen.yaml`：

```yaml
project:
  name: My Project
  description: 项目简介
  version: 1.0.0

generate:
  types:
    - readme
    - api
    - examples
  language: zh-CN  # 或 en-US
  model: qwen-plus  # 模型选择
  output_dir: ./docs

exclude:
  - "*/tests/*"
  - "*/node_modules/*"
  - "*/.git/*"
  - "*.min.js"
```

---

## 📖 使用场景

### 1. 开源项目文档
```bash
# 为你的 GitHub 项目生成专业文档
docgen generate --output README.md
```

### 2. API 文档自动生成
```bash
# 从代码注释和签名生成 API 文档
docgen generate --type api --output docs/API.md
```

### 3. 代码审查辅助
```bash
# 检查文档是否跟上代码变更
docgen check
```

### 4. 示例代码生成
```bash
# 为每个公共函数生成使用示例
docgen generate --type examples
```

---

## 🏗️ 架构设计

```
┌─────────────────────────────────────────────────┐
│                  DocGen AI                       │
├─────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────┐ │
│  │  代码解析器  │  │  AI 生成引擎  │  │ 文档模板 │ │
│  │  Parser     │→ │  Generator  │→ │ Templates│ │
│  └─────────────┘  └─────────────┘  └─────────┘ │
│         ↑                ↑                ↑     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────┐ │
│  │  文件遍历    │  │  LLM 调用    │  │ 输出渲染 │ │
│  │  Scanner    │  │  Client     │  │ Renderer │ │
│  └─────────────┘  └─────────────┘  └─────────┘ │
└─────────────────────────────────────────────────┘
```

---

## 📁 项目结构

```
docgen-ai/
├── src/
│   ├── __init__.py
│   ├── parser.py        # 代码解析器
│   ├── generator.py     # AI 生成引擎
│   ├── client.py        # LLM API 客户端
│   ├── templates.py     # 文档模板
│   └── docgen.py        # 主入口
├── docs/                # 生成的文档输出
├── examples/            # 使用示例
├── tests/               # 测试用例
├── requirements.txt     # Python 依赖
├── setup.py            # 安装配置
├── .docgen.yaml        # 配置文件示例
└── README.md           # 项目文档
```

---

## 🔧 配置选项

| 选项 | 说明 | 默认值 |
|------|------|--------|
| `model` | LLM 模型 | `qwen-plus` |
| `language` | 文档语言 | `zh-CN` |
| `output_dir` | 输出目录 | `./docs` |
| `exclude` | 排除路径 | 常见依赖目录 |
| `max_tokens` | 最大 token 数 | 4096 |
| `temperature` | 生成温度 | 0.7 |

---

## 🧪 测试

```bash
# 运行单元测试
pytest tests/

# 运行集成测试
python -m tests.integration

# 测试覆盖率
pytest --cov=src tests/
```

---

## 🤝 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](docs/CONTRIBUTING.md)

```bash
# Fork 项目
# 创建特性分支
git checkout -b feature/amazing-feature

# 提交更改
git commit -m 'Add some amazing feature'

# 推送到分支
git push origin feature/amazing-feature

# 创建 Pull Request
```

---

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

---

## 🙏 致谢

- 基于 [OpenAI](https://openai.com/) / [通义千问](https://tongyi.aliyun.com/) 等 LLM
- 灵感来源于 [AutoDoc](https://github.com/...), [Documind](https://github.com/...)

---

## 📬 联系方式

- 📧 Email: your-email@example.com
- 💬 Issues: [GitHub Issues](https://github.com/your-username/docgen-ai/issues)
- 🌐 Website: (待添加)

---

<div align="center">

**如果这个项目对你有帮助，请给个 ⭐ Star 支持一下！**

</div>
