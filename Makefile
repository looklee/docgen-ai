.PHONY: help install dev test lint format clean build docs publish

# 默认目标
help:
	@echo "DocGen AI - 可用命令："
	@echo ""
	@echo "  make install    - 安装项目依赖"
	@echo "  make dev        - 安装开发依赖"
	@echo "  make test       - 运行测试"
	@echo "  make lint       - 代码检查"
	@echo "  make format     - 格式化代码"
	@echo "  make clean      - 清理构建文件"
	@echo "  make build      - 构建分发包"
	@echo "  make docs       - 生成文档"
	@echo "  make publish    - 发布到 PyPI"
	@echo ""

# 安装依赖
install:
	pip install -e .

# 安装开发依赖
dev:
	pip install -e ".[dev]"

# 运行测试
test:
	pytest tests/ -v

# 运行测试并生成覆盖率报告
test-cov:
	pytest tests/ -v --cov=src --cov-report=html --cov-report=term-missing
	@echo "覆盖率报告已生成：htmlcov/index.html"

# 代码检查
lint:
	flake8 src/ tests/
	mypy src/

# 格式化代码
format:
	black src/ tests/
	black examples/

# 清理构建文件
clean:
	rm -rf build/ dist/ *.egg-info/
	rm -rf .pytest_cache/ .mypy_cache/
	rm -rf htmlcov/ .coverage
	rm -rf __pycache__/ src/__pycache__/ tests/__pycache__/
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type f -name "*.pyo" -delete 2>/dev/null || true
	@echo "清理完成"

# 构建分发包
build:
	python -m build

# 生成文档
docs:
	python -m src.docgen generate --type readme --output README.md
	python -m src.docgen generate --type api --output docs/API.md

# 发布到 PyPI
publish: clean build
	python -m twine upload dist/*

# 发布测试版本
publish-test: clean build
	python -m twine upload --repository testpypi dist/*
