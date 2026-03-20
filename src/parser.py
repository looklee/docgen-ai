"""
代码解析器 - 解析不同编程语言的代码结构
"""

import os
import ast
import json
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict


@dataclass
class CodeElement:
    """代码元素基类"""
    type: str  # function, class, method, etc.
    name: str
    file_path: str
    line_start: int
    line_end: int
    docstring: Optional[str] = None
    signature: Optional[str] = None
    description: Optional[str] = None


@dataclass
class Function(CodeElement):
    """函数"""
    parameters: List[Dict[str, Any]] = None
    return_type: Optional[str] = None
    decorators: List[str] = None
    
    def __post_init__(self):
        if self.parameters is None:
            self.parameters = []
        if self.decorators is None:
            self.decorators = []


@dataclass
class Class(CodeElement):
    """类"""
    methods: List[Function] = None
    attributes: List[Dict[str, Any]] = None
    base_classes: List[str] = None
    
    def __post_init__(self):
        if self.methods is None:
            self.methods = []
        if self.attributes is None:
            self.attributes = []
        if self.base_classes is None:
            self.base_classes = []


class CodeParser:
    """代码解析器"""
    
    def __init__(self, root_path: str, exclude_patterns: List[str] = None):
        self.root_path = Path(root_path)
        self.exclude_patterns = exclude_patterns or [
            "*/tests/*",
            "*/node_modules/*",
            "*/.git/*",
            "*.min.js",
            "__pycache__",
        ]
        self.elements: List[CodeElement] = []
    
    def parse_all(self) -> List[CodeElement]:
        """解析项目中所有代码文件"""
        self.elements = []
        
        for file_path in self._get_code_files():
            try:
                elements = self._parse_file(file_path)
                self.elements.extend(elements)
            except Exception as e:
                print(f"Warning: Failed to parse {file_path}: {e}")
        
        return self.elements
    
    def _get_code_files(self) -> List[Path]:
        """获取所有代码文件"""
        extensions = {
            "python": [".py"],
            "javascript": [".js", ".jsx"],
            "typescript": [".ts", ".tsx"],
            "go": [".go"],
            "java": [".java"],
        }
        
        all_extensions = set()
        for exts in extensions.values():
            all_extensions.update(exts)
        
        files = []
        for ext in all_extensions:
            files.extend(self.root_path.rglob(f"*{ext}"))
        
        # 过滤排除的文件
        filtered_files = []
        for file in files:
            if not self._should_exclude(file):
                filtered_files.append(file)
        
        return filtered_files
    
    def _should_exclude(self, file_path: Path) -> bool:
        """检查文件是否应该被排除"""
        path_str = str(file_path)
        for pattern in self.exclude_patterns:
            if pattern.startswith("*"):
                if pattern[1:] in path_str:
                    return True
            else:
                if path_str.startswith(pattern):
                    return True
        return False
    
    def _parse_file(self, file_path: Path) -> List[CodeElement]:
        """解析单个文件"""
        ext = file_path.suffix.lower()
        
        if ext == ".py":
            return self._parse_python(file_path)
        elif ext in [".js", ".jsx", ".ts", ".tsx"]:
            return self._parse_javascript(file_path)
        else:
            # 其他语言暂时只提取文件信息
            return [self._create_file_element(file_path)]
    
    def _parse_python(self, file_path: Path) -> List[CodeElement]:
        """解析 Python 文件"""
        elements = []
        
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            source = f.read()
        
        try:
            tree = ast.parse(source)
        except SyntaxError:
            return []
        
        rel_path = str(file_path.relative_to(self.root_path))
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) or isinstance(node, ast.AsyncFunctionDef):
                func = self._parse_python_function(node, rel_path, file_path)
                elements.append(func)
            
            elif isinstance(node, ast.ClassDef):
                cls = self._parse_python_class(node, rel_path, file_path)
                elements.append(cls)
        
        return elements
    
    def _parse_python_function(self, node, file_path: str, full_path: Path) -> Function:
        """解析 Python 函数"""
        # 获取参数信息
        parameters = []
        for arg in node.args.args:
            param = {"name": arg.arg, "type": None}
            if arg.annotation:
                param["type"] = ast.unparse(arg.annotation) if hasattr(ast, 'unparse') else str(arg.annotation)
            parameters.append(param)
        
        # 获取返回值类型
        return_type = None
        if node.returns:
            return_type = ast.unparse(node.returns) if hasattr(ast, 'unparse') else str(node.returns)
        
        # 获取装饰器
        decorators = []
        for decorator in node.decorator_list:
            if isinstance(decorator, ast.Name):
                decorators.append(decorator.id)
            elif isinstance(decorator, ast.Call):
                if isinstance(decorator.func, ast.Name):
                    decorators.append(decorator.func.id)
        
        # 获取文档字符串
        docstring = ast.get_docstring(node)
        
        return Function(
            type="function",
            name=node.name,
            file_path=file_path,
            line_start=node.lineno,
            line_end=node.end_lineno if hasattr(node, 'end_lineno') else node.lineno,
            docstring=docstring,
            signature=f"def {node.name}({', '.join(p['name'] for p in parameters)})",
            parameters=parameters,
            return_type=return_type,
            decorators=decorators
        )
    
    def _parse_python_class(self, node, file_path: str, full_path: Path) -> Class:
        """解析 Python 类"""
        # 获取基类
        base_classes = []
        for base in node.bases:
            if isinstance(base, ast.Name):
                base_classes.append(base.id)
        
        # 获取方法
        methods = []
        for item in node.body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                method = self._parse_python_function(item, file_path, full_path)
                method.type = "method"
                methods.append(method)
        
        # 获取文档字符串
        docstring = ast.get_docstring(node)
        
        return Class(
            type="class",
            name=node.name,
            file_path=file_path,
            line_start=node.lineno,
            line_end=node.end_lineno if hasattr(node, 'end_lineno') else node.lineno,
            docstring=docstring,
            methods=methods,
            base_classes=base_classes
        )
    
    def _parse_javascript(self, file_path: Path) -> List[CodeElement]:
        """解析 JavaScript/TypeScript 文件（简化版）"""
        # TODO: 使用 tree-sitter 进行更准确的解析
        elements = []
        rel_path = str(file_path.relative_to(self.root_path))
        
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        
        # 简单正则匹配（生产环境应该用 tree-sitter）
        import re
        
        for i, line in enumerate(lines):
            # 匹配函数
            func_match = re.match(r'(?:export\s+)?(?:async\s+)?function\s+(\w+)\s*\(([^)]*)\)', line)
            if func_match:
                elements.append(Function(
                    type="function",
                    name=func_match.group(1),
                    file_path=rel_path,
                    line_start=i + 1,
                    line_end=i + 1,
                    signature=line.strip()
                ))
            
            # 匹配类
            class_match = re.match(r'(?:export\s+)?class\s+(\w+)', line)
            if class_match:
                elements.append(Class(
                    type="class",
                    name=class_match.group(1),
                    file_path=rel_path,
                    line_start=i + 1,
                    line_end=i + 1
                ))
        
        return elements
    
    def _create_file_element(self, file_path: Path) -> CodeElement:
        """创建文件级别的元素"""
        rel_path = str(file_path.relative_to(self.root_path))
        
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        
        return CodeElement(
            type="file",
            name=file_path.name,
            file_path=rel_path,
            line_start=1,
            line_end=len(lines),
            description=f"File: {rel_path}"
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "root_path": str(self.root_path),
            "total_elements": len(self.elements),
            "elements": [asdict(e) for e in self.elements]
        }
    
    def to_json(self, indent: int = 2) -> str:
        """转换为 JSON 字符串"""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)
