#!/usr/bin/env python3
"""
DocGen AI 基础使用示例
"""

import os
from pathlib import Path

# 导入 DocGen AI
from src.parser import CodeParser
from src.generator import DocGenerator
from src.client import create_client


def example_basic():
    """基础使用示例"""
    print("=" * 50)
    print("基础使用示例")
    print("=" * 50)
    
    # 1. 创建代码解析器
    parser = CodeParser(
        root_path=".",  # 要解析的项目路径
        exclude_patterns=[
            "*/tests/*",
            "*/node_modules/*",
            "*/.git/*",
        ]
    )
    
    # 2. 解析代码
    print("\n📊 解析代码结构...")
    elements = parser.parse_all()
    print(f"✅ 解析完成：{len(elements)} 个代码元素")
    
    # 3. 创建 LLM 客户端
    print("\n🤖 连接 LLM...")
    llm_client = create_client(
        provider="dashscope",  # 或 "openai"
        model="qwen-plus"
    )
    
    # 4. 创建文档生成器
    generator = DocGenerator(
        parser=parser,
        llm_client=llm_client,
        language="zh-CN",
        output_dir="./docs"
    )
    
    # 5. 生成文档
    print("\n📝 生成文档...")
    generator.generate_all()
    
    print("\n🎉 完成！")


def example_custom():
    """自定义配置示例"""
    print("=" * 50)
    print("自定义配置示例")
    print("=" * 50)
    
    # 使用配置文件
    parser = CodeParser(
        root_path="/path/to/your/project",
        exclude_patterns=[
            "*/tests/*",
            "*/vendor/*",
            "*.min.js",
        ]
    )
    
    elements = parser.parse_all()
    
    llm_client = create_client(
        provider="dashscope",
        model="qwen-max",  # 使用更强大的模型
    )
    
    generator = DocGenerator(
        parser=parser,
        llm_client=llm_client,
        language="en-US",  # 生成英文文档
        output_dir="./generated_docs"
    )
    
    # 只生成 README
    generator.generate_readme(output_file="./README_AUTO.md")


def example_cli():
    """命令行使用示例"""
    print("=" * 50)
    print("命令行使用示例")
    print("=" * 50)
    print("""
# 生成当前项目的文档
docgen generate

# 指定项目路径
docgen generate /path/to/project

# 只生成 README
docgen generate --type readme

# 使用 OpenAI
docgen generate --provider openai --model gpt-3.5-turbo

# 指定输出文件
docgen generate --output ./docs/README.md

# 检查文档同步
docgen check

# 测试连接
docgen test
    """)


if __name__ == "__main__":
    # 确保设置了 API Key
    if not os.getenv("DASHSCOPE_API_KEY"):
        print("⚠️  请先设置 API Key:")
        print("  export DASHSCOPE_API_KEY='your-api-key'")
        print()
    
    # 运行示例
    example_basic()
    # example_custom()
    # example_cli()
