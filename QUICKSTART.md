# DocGen AI 快速开始指南 🚀

## 第一步：设置 API Key

### 使用通义千问（推荐）
```bash
# Windows PowerShell
$env:DASHSCOPE_API_KEY="your-api-key"

# Windows CMD
set DASHSCOPE_API_KEY=your-api-key

# Linux/Mac
export DASHSCOPE_API_KEY="your-api-key"
```

获取 Key: https://dashscope.console.aliyun.com/

### 或使用 OpenAI
```bash
export OPENAI_API_KEY="your-api-key"
```

---

## 第二步：安装依赖

```bash
cd docgen-ai

# 创建虚拟环境（推荐）
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# 安装依赖
pip install -r requirements.txt
```

---

## 第三步：测试安装

```bash
# 测试 LLM 连接
python -m src.docgen test

# 应该看到类似输出：
# 🧪 测试 LLM 连接 (dashscope/qwen-plus)...
# ✅ 连接成功！
# AI 回复：我是通义千问...
```

---

## 第四步：生成文档

### 方式 1：为当前项目生成
```bash
# 在项目根目录
python -m src.docgen generate
```

### 方式 2：为其他项目生成
```bash
# 指定项目路径
python -m src.docgen generate /path/to/other/project
```

### 方式 3：使用 CLI
```bash
# 安装为命令行工具
pip install -e .

# 使用 docgen 命令
docgen generate
docgen check
```

---

## 第五步：查看生成的文档

```bash
# 文档输出到 ./docs 目录
./docs/
├── README.md      # 项目说明文档
├── API.md         # API 参考文档
└── EXAMPLES.md    # 使用示例文档
```

---

## 常见问题

### Q: 提示 API Key 错误？
```bash
# 检查是否设置正确
echo $DASHSCOPE_API_KEY  # Linux/Mac
echo %DASHSCOPE_API_KEY%  # Windows CMD
$env:DASHSCOPE_API_KEY  # Windows PowerShell

# 确保 Key 有效，去控制台重新生成
```

### Q: 解析失败？
```bash
# 检查 Python 版本（需要 3.9+）
python --version

# 检查依赖是否安装完整
pip install -r requirements.txt
```

### Q: 生成的文档不满意？
```bash
# 修改配置文件 .docgen.yaml
# 调整 model 为更强大的模型（如 qwen-max）
# 调整 temperature 参数（0.3-0.9）
```

---

## 下一步

1. **自定义配置** - 编辑 `.docgen.yaml`
2. **贡献代码** - 查看 `docs/CONTRIBUTING.md`
3. **发布到 GitHub** - 创建仓库并推送
4. **分享给朋友** - 帮助他们也生成文档

---

## 支持

- 📧 Email: your-email@example.com
- 💬 Issues: https://github.com/your-username/docgen-ai/issues

---

**祝你使用愉快！** 🎉
