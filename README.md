# hello-github

一个最小化的现代 Python 项目骨架，使用 `src` 布局、`pyproject.toml` 打包，核心代码零外部依赖。

## 特性

- 📦 现代打包：`pyproject.toml` + hatchling，版本号单一来源（`src/hello_github/__init__.py`）
- 🧪 开箱即测：测试基于标准库 `unittest`，无需安装依赖即可运行
- 🔧 类型友好：包含 `py.typed`，配置好 strict mypy
- 🚀 CLI 入口：`python -m hello_github` 或安装后的 `hello-github` 命令
- ✅ CI：内置 GitHub Actions（多版本 Python + lint + 类型检查）

## 快速开始

```bash
# 运行测试（零依赖）
python -m unittest discover -s tests -v

# 直接运行 CLI
PYTHONPATH=src python -m hello_github Alice
# -> Hello, Alice!
```

## 安装为可编辑包

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
mypy
```

## 项目结构

```
hello-github/
├── src/hello_github/     # 源码（src 布局）
│   ├── __init__.py       # 版本与公共 API
│   ├── core.py           # 核心逻辑
│   ├── __main__.py       # CLI 入口
│   └── py.typed          # PEP 561 类型标记
├── tests/                # 测试
│   └── test_core.py
├── pyproject.toml        # 项目与工具配置
└── .github/workflows/ci.yml
```

## License

MIT
