"""
DocGen AI - 从代码库自动生成技术文档
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your-email@example.com"

from .parser import CodeParser
from .generator import DocGenerator
from .client import LLMClient

__all__ = ["CodeParser", "DocGenerator", "LLMClient"]
