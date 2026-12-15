# hello-github

一个现代化的 Python 全栈项目示例：**FastAPI 后端 API + 内置 Web 前端**，使用 `src` 布局和 `pyproject.toml` 打包。核心逻辑零依赖，Web 层按需安装。

## 特性

- 🚀 全栈：FastAPI 后端（REST API）+ 原生 JS 单页前端，无需构建工具
- 📦 现代打包：`pyproject.toml` + hatchling，版本号单一来源（`src/hello_github/__init__.py`）
- 🧪 测试完善：核心用 `unittest`、API 用 `fastapi.TestClient`
- 🔧 类型友好：包含 `py.typed`，配置好 strict mypy 与 ruff
- ⚙️ 一条命令启动：`hello-github --serve`，浏览器打开即见
- ✅ CI：内置 GitHub Actions（多版本 Python + lint + 类型检查 + 测试）

## 快速开始

### 1. 核心 CLI（零依赖）

```bash
python -m hello_github Alice        # -> Hello, Alice!
python -m hello_github              # -> Hello, World!
```

### 2. 运行 Web 全栈应用

```bash
# 安装 Web 依赖（首次）
python -m pip install -e ".[web]"

# 启动服务
python -m hello_github --serve
# 打开 http://127.0.0.1:8000
```

前端页面会调用后端 API；也可以直接访问 API：

- `GET  /api/health` — 健康检查
- `GET  /api/greet?name=Alice` — 查询参数问候
- `POST /api/greet`  body `{"name": "Alice"}` — JSON 问候
- `GET  /docs` — 自动生成的 Swagger UI

### 3. 开发

```bash
python -m pip install -e ".[web,dev]"
pytest                 # 全部测试
ruff check .           # lint
mypy                   # 类型检查
```

## API 一览

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/` | Web 前端页面 |
| GET | `/api/health` | 健康检查 + 版本 |
| GET | `/api/greet?name=` | 问候（query） |
| POST | `/api/greet` | 问候（JSON body） |
| GET | `/docs` | Swagger 文档 |

## 项目结构

```
hello-github/
├── src/hello_github/
│   ├── __init__.py          # 版本与公共 API
│   ├── core.py              # 核心业务逻辑
│   ├── __main__.py          # CLI / 服务启动入口
│   ├── py.typed             # PEP 561 类型标记
│   ├── api/                 # FastAPI 后端
│   │   ├── app.py           # app factory
│   │   ├── routes.py        # 路由
│   │   └── schemas.py       # Pydantic 模型
│   └── static/              # 前端
│       └── index.html
├── tests/
│   ├── test_core.py
│   └── test_api.py
├── pyproject.toml
└── .github/workflows/ci.yml
```

## License

MIT
