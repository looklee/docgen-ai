"""
DocGen AI - 从代码库自动生成技术文档

一个基于 LLM 的智能文档生成工具，支持多种编程语言和文档格式。
"""

__version__ = "0.1.0"
__author__ = "looklee"
__email__ = "47183@users.noreply.github.com"
__license__ = "MIT"

# 核心类
from .parser import CodeParser, CodeElement, Function, Class
from .generator import DocGenerator
from .client import BaseLLMClient, DashScopeClient, OpenAIClient, create_client

# 命令行入口
from .docgen import cli

__all__ = [
    # 版本信息
    "__version__",
    "__author__",
    "__email__",
    "__license__",
    # 解析器
    "CodeParser",
    "CodeElement",
    "Function",
    "Class",
    # 生成器
    "DocGenerator",
    # 客户端
    "BaseLLMClient",
    "DashScopeClient",
    "OpenAIClient",
    "create_client",
    # CLI
    "cli",
]
