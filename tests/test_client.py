"""
测试 LLM 客户端
"""

import pytest
import os
from unittest.mock import Mock, patch

from src.client import BaseLLMClient, DashScopeClient, OpenAIClient, create_client


class MockLLMClient(BaseLLMClient):
    """模拟 LLM 客户端用于测试"""

    def generate(self, prompt: str, **kwargs) -> str:
        return "Mock response"


class TestBaseLLMClient:
    """测试基类"""

    def test_abstract_method(self):
        """测试抽象方法"""
        with pytest.raises(TypeError):
            client = BaseLLMClient()


class TestDashScopeClient:
    """测试通义千问客户端"""

    def test_init_with_api_key(self):
        """测试初始化时传入 API Key"""
        client = DashScopeClient(api_key="test-key")
        assert client.api_key == "test-key"
        assert client.model == "qwen-plus"

    def test_init_with_model(self):
        """测试初始化时指定模型"""
        client = DashScopeClient(api_key="test-key", model="qwen-max")
        assert client.model == "qwen-max"

    def test_init_without_api_key(self):
        """测试未提供 API Key 时抛出异常"""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="DASHSCOPE_API_KEY"):
                DashScopeClient()

    def test_generate(self):
        """测试生成文本"""
        client = DashScopeClient(api_key="test-key")

        # Mock dashscope 的响应
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.output = Mock()
        mock_response.output.text = "Generated content"
        mock_response.usage = Mock()
        mock_response.usage.output_tokens = 100

        with patch.object(client.client.Generation, 'call', return_value=mock_response):
            result = client.generate("Test prompt")
            assert result == "Generated content"


class TestOpenAIClient:
    """测试 OpenAI 客户端"""

    def test_init_with_api_key(self):
        """测试初始化时传入 API Key"""
        client = OpenAIClient(api_key="test-key")
        assert client.api_key == "test-key"
        assert client.model == "gpt-3.5-turbo"

    def test_init_with_model(self):
        """测试初始化时指定模型"""
        client = OpenAIClient(api_key="test-key", model="gpt-4")
        assert client.model == "gpt-4"

    def test_init_without_api_key(self):
        """测试未提供 API Key 时抛出异常"""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="OPENAI_API_KEY"):
                OpenAIClient()


class TestCreateClient:
    """测试工厂函数"""

    def test_create_dashscope_client(self):
        """测试创建 DashScope 客户端"""
        with patch.dict(os.environ, {"DASHSCOPE_API_KEY": "test-key"}):
            client = create_client("dashscope")
            assert isinstance(client, DashScopeClient)

    def test_create_openai_client(self):
        """测试创建 OpenAI 客户端"""
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}):
            client = create_client("openai")
            assert isinstance(client, OpenAIClient)

    def test_create_invalid_provider(self):
        """测试无效的提供商"""
        with pytest.raises(ValueError, match="Unsupported provider"):
            create_client("invalid-provider")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
