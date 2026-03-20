"""
测试代码解析器
"""

import pytest
import tempfile
import os
from pathlib import Path

from src.parser import CodeParser, Function, Class


class TestCodeParser:
    """测试代码解析器"""
    
    def test_parse_python_function(self):
        """测试解析 Python 函数"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # 创建测试文件
            test_file = Path(tmpdir) / "test.py"
            test_file.write_text("""
def hello(name: str) -> str:
    '''打招呼函数'''
    return f"Hello, {name}!"

async def fetch_data(url: str):
    '''获取数据'''
    pass
""")
            
            parser = CodeParser(tmpdir)
            elements = parser.parse_all()
            
            assert len(elements) == 2
            assert all(isinstance(e, Function) for e in elements)
            assert elements[0].name == "hello"
            assert elements[0].docstring == "打招呼函数"
    
    def test_parse_python_class(self):
        """测试解析 Python 类"""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test.py"
            test_file.write_text("""
class Person:
    '''人员类'''
    
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        '''打招呼'''
        return f"Hi, I'm {self.name}"
""")
            
            parser = CodeParser(tmpdir)
            elements = parser.parse_all()
            
            assert len(elements) == 1
            assert isinstance(elements[0], Class)
            assert elements[0].name == "Person"
            assert len(elements[0].methods) == 2
    
    def test_exclude_patterns(self):
        """测试排除模式"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # 创建正常文件
            normal_file = Path(tmpdir) / "normal.py"
            normal_file.write_text("def func(): pass")
            
            # 创建测试目录文件
            test_dir = Path(tmpdir) / "tests"
            test_dir.mkdir()
            test_file = test_dir / "test.py"
            test_file.write_text("def test_func(): pass")
            
            parser = CodeParser(tmpdir)
            elements = parser.parse_all()
            
            # 应该只解析正常文件，排除 tests 目录
            assert len(elements) == 1
            assert elements[0].file_path == "normal.py"
    
    def test_to_dict(self):
        """测试转换为字典"""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test.py"
            test_file.write_text("""
def add(a: int, b: int) -> int:
    '''加法'''
    return a + b
""")
            
            parser = CodeParser(tmpdir)
            parser.parse_all()
            
            result = parser.to_dict()
            
            assert "root_path" in result
            assert "total_elements" in result
            assert "elements" in result
            assert result["total_elements"] == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
