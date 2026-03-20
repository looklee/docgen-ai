"""
测试文档生成器
"""

import pytest
import tempfile
from pathlib import Path

from src.parser import CodeParser
from src.generator import DocGenerator


class MockLLMClient:
    """模拟 LLM 客户端用于测试"""
    
    def generate(self, prompt: str, **kwargs) -> str:
        return "# Mock Documentation\n\nThis is mock content."


class TestDocGenerator:
    """测试文档生成器"""
    
    def test_generate_readme(self):
        """测试生成 README"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # 创建测试代码
            test_file = Path(tmpdir) / "test.py"
            test_file.write_text("""
def hello(name: str) -> str:
    '''打招呼'''
    return f"Hello, {name}!"
""")
            
            # 创建解析器
            parser = CodeParser(tmpdir)
            parser.parse_all()
            
            # 创建生成器
            output_dir = Path(tmpdir) / "docs"
            generator = DocGenerator(
                parser=parser,
                llm_client=MockLLMClient(),
                output_dir=str(output_dir)
            )
            
            # 生成 README
            content = generator.generate_readme()
            
            assert content is not None
            assert (output_dir / "README.md").exists()
    
    def test_check_sync(self):
        """测试同步检查"""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_file = Path(tmpdir) / "test.py"
            test_file.write_text("""
def add(a, b):
    return a + b
""")
            
            parser = CodeParser(tmpdir)
            parser.parse_all()
            
            output_dir = Path(tmpdir) / "docs"
            generator = DocGenerator(
                parser=parser,
                llm_client=MockLLMClient(),
                output_dir=str(output_dir)
            )
            
            result = generator.check_sync()
            
            assert "total_functions" in result
            assert "total_classes" in result
            assert "issues" in result
            assert "is_synced" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
