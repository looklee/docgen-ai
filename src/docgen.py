#!/usr/bin/env python3
"""
DocGen AI - 命令行入口
"""

import click
import yaml
from pathlib import Path
from typing import Optional, List

from .parser import CodeParser
from .generator import DocGenerator
from .client import create_client


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """DocGen AI - 从代码库自动生成技术文档"""
    pass


@cli.command()
@click.argument("path", type=click.Path(exists=True), default=".")
@click.option(
    "--type", "-t",
    "doc_type",
    type=click.Choice(["readme", "api", "examples", "all"]),
    default="all",
    help="生成的文档类型"
)
@click.option(
    "--output", "-o",
    type=click.Path(),
    default=None,
    help="输出文件路径"
)
@click.option(
    "--config", "-c",
    type=click.Path(exists=True),
    default=".docgen.yaml",
    help="配置文件路径"
)
@click.option(
    "--provider", "-p",
    type=click.Choice(["dashscope", "openai"]),
    default="dashscope",
    help="LLM 提供商"
)
@click.option(
    "--model", "-m",
    type=str,
    default="qwen-plus",
    help="LLM 模型名称"
)
@click.option(
    "--language", "-l",
    type=str,
    default="zh-CN",
    help="文档语言"
)
def generate(path, doc_type, output, config, provider, model, language):
    """生成文档"""
    click.echo(f"🚀 开始生成文档...")
    click.echo(f"📁 项目路径：{Path(path).resolve()}")
    
    # 加载配置
    config_data = load_config(config)
    
    # 合并配置
    provider = config_data.get("provider", provider)
    model = config_data.get("model", model)
    language = config_data.get("language", language)
    output_dir = config_data.get("output_dir", output or "./docs")
    exclude = config_data.get("exclude", [])
    
    # 创建解析器
    click.echo("📊 解析代码结构...")
    parser = CodeParser(path, exclude_patterns=exclude)
    elements = parser.parse_all()
    click.echo(f"✅ 解析完成：{len(elements)} 个代码元素")
    
    # 创建客户端
    click.echo(f"🤖 连接 LLM ({provider}/{model})...")
    try:
        llm_client = create_client(provider=provider, model=model)
    except Exception as e:
        click.echo(f"❌ 无法创建 LLM 客户端：{e}")
        click.echo("请确保已设置 API Key:")
        click.echo("  - DashScope: export DASHSCOPE_API_KEY='your-key'")
        click.echo("  - OpenAI: export OPENAI_API_KEY='your-key'")
        return
    
    # 创建生成器
    generator = DocGenerator(
        parser=parser,
        llm_client=llm_client,
        language=language,
        output_dir=output_dir
    )
    
    # 生成文档
    if doc_type == "all":
        generator.generate_all()
    elif doc_type == "readme":
        generator.generate_readme(output)
    elif doc_type == "api":
        generator.generate_api_docs(output)
    elif doc_type == "examples":
        generator.generate_examples(output)
    
    click.echo("🎉 完成！")


@cli.command()
@click.argument("path", type=click.Path(exists=True), default=".")
@click.option(
    "--config", "-c",
    type=click.Path(exists=True),
    default=".docgen.yaml",
    help="配置文件路径"
)
def check(path, config):
    """检查文档与代码同步状态"""
    click.echo("🔍 检查文档同步状态...")
    
    # 加载配置
    config_data = load_config(config)
    exclude = config_data.get("exclude", [])
    output_dir = config_data.get("output_dir", "./docs")
    
    # 创建解析器
    parser = CodeParser(path, exclude_patterns=exclude)
    parser.parse_all()
    
    # 创建生成器
    from .client import create_client
    try:
        llm_client = create_client(provider="dashscope")
    except:
        llm_client = None
    
    generator = DocGenerator(
        parser=parser,
        llm_client=llm_client,
        output_dir=output_dir
    )
    
    # 检查同步
    result = generator.check_sync()
    
    click.echo(f"\n📊 统计信息:")
    click.echo(f"  函数数量：{result['total_functions']}")
    click.echo(f"  类数量：{result['total_classes']}")
    
    if result["issues"]:
        click.echo(f"\n⚠️  发现 {len(result['issues'])} 个问题:")
        for issue in result["issues"]:
            click.echo(f"  - {issue['message']} ({issue['file']})")
    else:
        click.echo("\n✅ 文档状态良好！")
    
    click.echo(f"\n同步状态：{'✅ 已同步' if result['is_synced'] else '⚠️  需更新'}")


@cli.command()
@click.option("--provider", "-p", default="dashscope", help="LLM 提供商")
@click.option("--model", "-m", default="qwen-plus", help="LLM 模型")
def test(provider, model):
    """测试 LLM 连接"""
    click.echo(f"🧪 测试 LLM 连接 ({provider}/{model})...")
    
    try:
        client = create_client(provider=provider, model=model)
        response = client.generate("用一句话介绍你自己")
        click.echo(f"✅ 连接成功！")
        click.echo(f"AI 回复：{response}")
    except Exception as e:
        click.echo(f"❌ 连接失败：{e}")


def load_config(config_path: str) -> dict:
    """加载配置文件"""
    path = Path(config_path)
    if not path.exists():
        return {}
    
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except Exception as e:
        click.echo(f"⚠️  加载配置文件失败：{e}")
        return {}


if __name__ == "__main__":
    cli()
