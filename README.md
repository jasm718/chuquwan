# 出行 Agent

一个面向“周边闲逛 / 半日一天游”的聊天式出行 Agent。

当前实现包含：

- `frontend/`：基于 `Vite + React + shadcn/ui` 的轻量聊天界面
- `backend/`：基于 `FastAPI + OpenAI Agents SDK` 的后端服务
- `docs/superpowers/`：设计文档与实现计划

## 本地启动

### 1. 准备环境变量

复制 `.env.example`：

```bash
cp .env.example .env
```

如果你使用的是兼容 OpenAI 协议的第三方模型服务，还需要按需填写：

```bash
OPENAI_API_KEY=你的第三方平台密钥
OPENAI_BASE_URL=https://你的第三方兼容地址/v1
OPENAI_MODEL=对应模型名
OPENAI_API_MODE=responses
```

说明：

- 如果第三方支持 `Responses API`，优先用 `OPENAI_API_MODE=responses`
- 如果第三方只兼容 `Chat Completions API`，改成 `OPENAI_API_MODE=chat_completions`
- 并不是所有“OpenAI 兼容”服务都完整支持函数调用、结构化输出和 Responses API，这会直接影响 Agent 可用性

### 2. 启动 PostgreSQL

当前默认使用 Docker：

```bash
docker run -d \
  --name travel-agent-postgres \
  -e POSTGRES_DB=travel_agent \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -p 5432:5432 \
  postgres:16
```

### 3. 启动后端

```bash
cd backend
export PATH="/Users/jasm/.local/bin:$PATH"
export DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/travel_agent"
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

### 4. 启动前端

```bash
cd frontend
pnpm dev
```

## 测试

后端单测与集成测试：

```bash
cd backend
export PATH="/Users/jasm/.local/bin:$PATH"
uv run pytest tests/unit tests/integration
```

前端构建验证：

```bash
cd frontend
pnpm build
```

前端端到端测试：

```bash
cd frontend
pnpm playwright test
```

## 当前状态

当前 MVP 已经支持：

- 用户输入模糊需求
- 后端根据最小信息集优先追问出行方式
- 前端展示助手追问
- PostgreSQL 持久化模型与 Alembic 初始迁移
- OpenAI Agents SDK 主控 Agent 和 Python function tools 的最小接入
