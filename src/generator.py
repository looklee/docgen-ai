"""
文档生成器 - 使用 AI 生成各类技术文档
"""

import os
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime

from .parser import CodeParser, CodeElement, Function, Class
from .client import create_client, BaseLLMClient


class DocGenerator:
    """文档生成器"""
    
    def __init__(
        self,
        parser: CodeParser,
        llm_client: BaseLLMClient,
        language: str = "zh-CN",
        output_dir: str = "./docs"
    ):
        self.parser = parser
        self.llm = llm_client
        self.language = language
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_readme(self, output_file: Optional[str] = None) -> str:
        """生成 README 文档"""
        print("📝 生成 README...")
        
        # 收集项目信息
        project_info = self._collect_project_info()
        
        # 构建提示词
        prompt = self._build_readme_prompt(project_info)
        
        # 调用 AI 生成
        content = self.llm.generate(prompt)
        
        # 保存文件
        output_path = output_file or (self.output_dir / "README.md")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"✅ README 已保存至：{output_path}")
        return content
    
    def generate_api_docs(self, output_file: Optional[str] = None) -> str:
        """生成 API 文档"""
        print("📚 生成 API 文档...")
        
        elements = self.parser.elements
        functions = [e for e in elements if isinstance(e, Function)]
        classes = [e for e in elements if isinstance(e, Class)]
        
        # 构建提示词
        prompt = self._build_api_prompt(functions, classes)
        
        # 调用 AI 生成
        content = self.llm.generate(prompt)
        
        # 保存文件
        output_path = output_file or (self.output_dir / "API.md")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"✅ API 文档已保存至：{output_path}")
        return content
    
    def generate_examples(self, output_file: Optional[str] = None) -> str:
        """生成使用示例"""
        print("💡 生成使用示例...")
        
        elements = self.parser.elements
        functions = [e for e in elements if isinstance(e, Function) and e.docstring]
        
        # 构建提示词
        prompt = self._build_examples_prompt(functions)
        
        # 调用 AI 生成
        content = self.llm.generate(prompt)
        
        # 保存文件
        output_path = output_file or (self.output_dir / "EXAMPLES.md")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"✅ 使用示例已保存至：{output_path}")
        return content
    
    def generate_all(self) -> Dict[str, str]:
        """生成所有文档"""
        results = {}
        
        results["readme"] = self.generate_readme()
        results["api"] = self.generate_api_docs()
        results["examples"] = self.generate_examples()
        
        print("\n🎉 所有文档生成完成！")
        return results
    
    def check_sync(self) -> Dict[str, Any]:
        """检查文档与代码同步状态"""
        print("🔍 检查文档同步状态...")
        
        # 简单检查：统计代码元素数量和文档中提到的数量
        elements = self.parser.elements
        functions = [e for e in elements if isinstance(e, Function)]
        classes = [e for e in elements if isinstance(e, Class)]
        
        # 检查 README
        readme_path = self.output_dir / "README.md"
        api_path = self.output_dir / "API.md"
        
        issues = []
        
        if not readme_path.exists():
            issues.append({
                "type": "missing",
                "file": str(readme_path),
                "message": "README 文档不存在"
            })
        
        if not api_path.exists():
            issues.append({
                "type": "missing",
                "file": str(api_path),
                "message": "API 文档不存在"
            })
        
        # TODO: 更深入的同步检查
        
        return {
            "total_functions": len(functions),
            "total_classes": len(classes),
            "issues": issues,
            "is_synced": len(issues) == 0
        }
    
    def _collect_project_info(self) -> Dict[str, Any]:
        """收集项目信息"""
        elements = self.parser.elements
        
        # 统计
        functions = [e for e in elements if isinstance(e, Function)]
        classes = [e for e in elements if isinstance(e, Class)]
        
        # 按文件分组
        files = {}
        for elem in elements:
            if elem.file_path not in files:
                files[elem.file_path] = []
            files[elem.file_path].append(elem)
        
        return {
            "total_elements": len(elements),
            "total_functions": len(functions),
            "total_classes": len(classes),
            "total_files": len(files),
            "elements": elements,
            "functions": functions,
            "classes": classes,
            "files": files,
        }
    
    def _build_readme_prompt(self, project_info: Dict[str, Any]) -> str:
        """构建 README 生成提示词"""
        elements_summary = self._summarize_elements(project_info["elements"], max_elements=20)
        
        return f"""你是一个专业的技术文档撰写者。请根据以下代码结构信息，生成一份专业的 README 文档。

## 项目信息
- 代码元素总数：{project_info["total_elements"]}
- 函数数量：{project_info["total_functions"]}
- 类数量：{project_info["total_classes"]}
- 文件数量：{project_info["total_files"]}

## 主要代码元素
{elements_summary}

## 要求
1. 使用 Markdown 格式
2. 语言：{"中文" if self.language == "zh-CN" else "English"}
3. 包含以下章节：
   - 项目简介（一句话说明这是什么）
   - 特性列表
   - 安装说明
   - 快速开始
   - 使用示例
   - API 概览
   - 贡献指南
4. 语气专业但友好
5. 适当使用 emoji 增加可读性

请生成完整的 README 内容："""
    
    def _build_api_prompt(self, functions: List[Function], classes: List[Class]) -> str:
        """构建 API 文档提示词"""
        func_list = "\n".join([
            f"- {f.name}: {f.docstring[:100] if f.docstring else '无描述'}..."
            for f in functions[:30]
        ])
        
        class_list = "\n".join([
            f"- {c.name}: {c.docstring[:100] if c.docstring else '无描述'}... ({len(c.methods)} 个方法)"
            for c in classes[:20]
        ])
        
        return f"""你是一个专业的 API 文档撰写者。请根据以下代码信息，生成详细的 API 参考文档。

## 函数列表
{func_list}

## 类列表
{class_list}

## 要求
1. 使用 Markdown 格式
2. 语言：{"中文" if self.language == "zh-CN" else "English"}
3. 每个函数/类包含：
   - 名称和签名
   - 功能描述
   - 参数说明
   - 返回值说明
   - 使用示例
4. 按功能分组组织
5. 添加目录导航

请生成完整的 API 文档："""
    
    def _build_examples_prompt(self, functions: List[Function]) -> str:
        """构建使用示例提示词"""
        func_list = "\n".join([
            f"- {f.name}({', '.join(p['name'] for p in f.parameters)}): {f.docstring[:50] if f.docstring else '无描述'}..."
            for f in functions[:20]
        ])
        
        return f"""你是一个专业的技术布道师。请根据以下函数信息，生成实用的使用示例文档。

## 可用函数
{func_list}

## 要求
1. 使用 Markdown 格式
2. 语言：{"中文" if self.language == "zh-CN" else "English"}
3. 包含：
   - 基础使用示例（5-10 个常见场景）
   - 进阶使用示例（2-3 个复杂场景）
   - 最佳实践建议
   - 常见错误和解决方案
4. 代码示例要完整可运行
5. 添加注释说明关键步骤

请生成完整的使用示例文档："""
    
    def _summarize_elements(self, elements: List[CodeElement], max_elements: int = 20) -> str:
        """总结代码元素"""
        summary_lines = []
        
        for elem in elements[:max_elements]:
            desc = elem.docstring[:50] if elem.docstring else "无描述"
            summary_lines.append(f"- {elem.type}: {elem.name} - {desc}...")
        
        if len(elements) > max_elements:
            summary_lines.append(f"- ... 还有 {len(elements) - max_elements} 个元素")
        
        return "\n".join(summary_lines)
