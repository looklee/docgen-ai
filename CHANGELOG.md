# Changelog

所有重要的项目变更都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
项目遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### Added
- 初始版本发布
- 支持 Python/JavaScript/TypeScript/Go/Java 代码解析
- 支持生成 README/API 文档/使用示例
- 支持 DashScope(通义千问) 和 OpenAI 两种 LLM 提供商
- 命令行工具 `docgen` 和 `docgen-ai`
- 配置文件 `.docgen.yaml` 支持
- 文档与代码同步检查功能
- 完整的测试套件

### Changed
- 无

### Deprecated
- 无

### Removed
- 无

### Fixed
- 无

### Security
- 无

---

## [0.1.0] - 2026-03-21

### Added
- 初始版本
- 核心功能实现：
  - `CodeParser` - 多语言代码解析器
  - `DocGenerator` - AI 文档生成器
  - `LLMClient` - LLM API 客户端抽象
  - `DashScopeClient` - 通义千问客户端
  - `OpenAIClient` - OpenAI 客户端
- 命令行界面
- 项目文档和示例

[Unreleased]: https://github.com/looklee/docgen-ai/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/looklee/docgen-ai/releases/tag/v0.1.0
