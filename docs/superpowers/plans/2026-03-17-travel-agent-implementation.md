# 出行 Agent 实现计划

> **给执行型 Agent：** 必须使用 `superpowers:subagent-driven-development`（如果支持子代理）或 `superpowers:executing-plans` 来执行本计划。计划步骤使用 `- [ ]` 复选框语法跟踪。

**目标：** 构建一个聊天式周边出行 Agent。它能逐步补齐用户意图，基于用户画像和出行方式生成 2-3 个候选方案，调用工具校验天气、路线和 POI 可行性，并在关键动作前征求确认。

**架构：** 采用前后端分离结构。前端使用 `Vite + React + shadcn/ui` 提供轻量聊天界面；后端使用 `FastAPI + OpenAI Agents SDK` 构建主控 Agent 和工具层。业务状态推进、用户画像、候选方案、确认动作等都通过 Python 应用层和 PostgreSQL 持久化，避免仅靠模型上下文维持状态。

**技术栈：** Vite、React、TypeScript、shadcn/ui、Tailwind CSS、FastAPI、OpenAI Agents SDK（Python）、Pydantic、SQLAlchemy、Alembic、PostgreSQL、pytest、Playwright

---

## 一、建议目录结构

### 前端

- `frontend/package.json`：前端脚本和依赖
- `frontend/vite.config.ts`：Vite 配置
- `frontend/tsconfig.json`：TypeScript 配置
- `frontend/src/main.tsx`：应用入口
- `frontend/src/App.tsx`：聊天页面根组件
- `frontend/src/components/chat-shell.tsx`：聊天容器
- `frontend/src/components/message-list.tsx`：消息列表
- `frontend/src/components/chat-input.tsx`：输入框和快捷选项
- `frontend/src/components/plan-card.tsx`：候选方案卡片
- `frontend/src/components/status-badges.tsx`：已核实 / 待确认标签
- `frontend/src/lib/api.ts`：调用后端 API
- `frontend/src/lib/types.ts`：前端共享类型
- `frontend/src/index.css`：全局样式

### 后端

- `backend/pyproject.toml`：Python 项目配置和依赖
- `backend/app/main.py`：FastAPI 入口
- `backend/app/api/chat.py`：聊天接口
- `backend/app/api/actions.py`：确认后动作接口，例如导航链接生成
- `backend/app/core/config.py`：配置读取
- `backend/app/db/session.py`：数据库连接与会话
- `backend/app/db/models.py`：SQLAlchemy 模型
- `backend/app/db/migrations/`：Alembic 迁移
- `backend/app/schemas/user_profile.py`：用户画像 Pydantic 模型
- `backend/app/schemas/trip_session.py`：会话状态模型
- `backend/app/schemas/candidate_plan.py`：候选方案模型
- `backend/app/schemas/agent_payload.py`：Agent 输入输出结构
- `backend/app/repositories/user_profile_repo.py`：画像读写
- `backend/app/repositories/trip_session_repo.py`：会话读写
- `backend/app/repositories/chat_message_repo.py`：消息记录读写
- `backend/app/agent/context.py`：RunContext 依赖对象
- `backend/app/agent/travel_agent.py`：主控 Agent 定义
- `backend/app/agent/runner.py`：Agent 运行入口
- `backend/app/agent/instructions.py`：主控 Agent 指令模板
- `backend/app/agent/guards.py`：输入输出守卫
- `backend/app/services/question_strategy.py`：提问策略
- `backend/app/services/mobility_planner.py`：出行方式约束与可达性评估
- `backend/app/services/plan_generator.py`：候选方案生成
- `backend/app/services/plan_ranker.py`：候选方案排序
- `backend/app/services/profile_writeback.py`：画像回写策略
- `backend/app/providers/weather.py`：天气 Provider
- `backend/app/providers/mobility.py`：路线 / 通勤 Provider
- `backend/app/providers/poi.py`：POI 搜索与校验 Provider
- `backend/app/providers/navigation.py`：导航 Provider
- `backend/app/tools/profile_tools.py`：画像相关 tools
- `backend/app/tools/session_tools.py`：会话状态 tools
- `backend/app/tools/weather_tools.py`：天气 tools
- `backend/app/tools/mobility_tools.py`：出行与路线 tools
- `backend/app/tools/poi_tools.py`：POI tools
- `backend/app/tools/navigation_tools.py`：导航 tools

### 测试

- `backend/tests/unit/test_user_profile_schema.py`
- `backend/tests/unit/test_trip_session_schema.py`
- `backend/tests/unit/test_question_strategy.py`
- `backend/tests/unit/test_mobility_planner.py`
- `backend/tests/unit/test_plan_generator.py`
- `backend/tests/unit/test_profile_writeback.py`
- `backend/tests/integration/test_travel_agent_runner.py`
- `backend/tests/integration/test_provider_fallbacks.py`
- `frontend/e2e/chat-planning.spec.ts`

### 文档与环境

- `README.md`：本地启动方式和架构说明
- `.env.example`：环境变量模板

## 二、执行前假设

- 前端使用 `pnpm`
- 后端使用 `uv`
- PostgreSQL 本地可用
- 第一版先以 mock / fixture provider 跑通，再接真实 provider
- Agent 采用单主控 Agent + 多个 Python function tools

## 三、任务拆解

### 任务 1：初始化前后端工程骨架

**文件：**
- 创建：`frontend/package.json`
- 创建：`frontend/vite.config.ts`
- 创建：`frontend/tsconfig.json`
- 创建：`frontend/src/main.tsx`
- 创建：`frontend/src/App.tsx`
- 创建：`backend/pyproject.toml`
- 创建：`backend/app/main.py`
- 创建：`README.md`

- [ ] **步骤 1：初始化前端 Vite 工程和后端 FastAPI 工程**

运行：

```bash
git init
mkdir -p frontend backend
cd frontend && pnpm create vite . --template react-ts
cd ../backend && uv init --package
```

预期：前后端基础目录创建完成，项目可继续安装依赖

- [ ] **步骤 2：安装前端依赖并初始化 shadcn/ui**

运行：

```bash
cd frontend
pnpm add react-router-dom clsx tailwind-merge lucide-react
pnpm add -D tailwindcss postcss autoprefixer playwright
pnpm dlx shadcn@latest init
```

预期：shadcn/ui 初始化成功，Tailwind 和基础组件体系可用

- [ ] **步骤 3：安装后端依赖**

运行：

```bash
cd backend
uv add fastapi uvicorn openai-agents pydantic sqlalchemy psycopg[binary] alembic python-dotenv
uv add --dev pytest pytest-asyncio httpx ruff
```

预期：后端依赖安装完成

- [ ] **步骤 4：写一个前后端都能启动的最小骨架**

前端 `frontend/src/App.tsx` 最小内容示例：

```tsx
export default function App() {
  return <h1>出行 Agent</h1>;
}
```

后端 `backend/app/main.py` 最小内容示例：

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
```

- [ ] **步骤 5：验证前后端基础可运行**

运行：

```bash
cd frontend && pnpm dev
cd backend && uv run uvicorn app.main:app --reload
```

预期：前端页面可打开，后端 `/health` 返回 `{"status": "ok"}`

- [ ] **步骤 6：提交初始化代码**

```bash
git add .
git commit -m "chore: 初始化前后端工程骨架"
```

### 任务 2：建立数据库模型和基础持久化

**文件：**
- 创建：`backend/app/db/session.py`
- 创建：`backend/app/db/models.py`
- 创建：`backend/app/db/migrations/`
- 创建：`backend/app/schemas/user_profile.py`
- 创建：`backend/app/schemas/trip_session.py`
- 创建：`backend/app/schemas/candidate_plan.py`
- 创建：`backend/app/repositories/user_profile_repo.py`
- 创建：`backend/app/repositories/trip_session_repo.py`
- 创建：`backend/tests/unit/test_user_profile_schema.py`
- 创建：`backend/tests/unit/test_trip_session_schema.py`

- [ ] **步骤 1：先写失败的 schema 测试**

```python
from app.schemas.user_profile import UserProfile
from app.schemas.trip_session import TripSession


def test_user_profile_supports_mobility_preferences():
    profile = UserProfile(
        id="u1",
        home_city="上海",
        mobility_preferences=["public_transit", "shared_bike"],
    )
    assert "public_transit" in profile.mobility_preferences


def test_trip_session_tracks_missing_slots():
    session = TripSession(
        id="s1",
        status="clarifying",
        missing_slots=["time_scope", "mobility_options"],
    )
    assert "mobility_options" in session.missing_slots
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_user_profile_schema.py backend/tests/unit/test_trip_session_schema.py
```

预期：失败，提示模块不存在或 schema 未定义

- [ ] **步骤 3：实现 Pydantic schema 与 SQLAlchemy 模型**

需要建模：

- 用户画像
- 会话状态
- 聊天消息
- 候选方案快照

- [ ] **步骤 4：接入 Alembic 并创建 PostgreSQL 初始迁移**

运行：

```bash
cd backend
uv run alembic init app/db/migrations
uv run alembic revision --autogenerate -m "init tables"
uv run alembic upgrade head
```

预期：本地 PostgreSQL 中生成初始表结构

- [ ] **步骤 5：重跑 schema 测试**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_user_profile_schema.py backend/tests/unit/test_trip_session_schema.py
```

预期：通过

- [ ] **步骤 6：提交数据库基础层**

```bash
git add backend/app/db backend/app/schemas backend/app/repositories backend/tests/unit
git commit -m "feat: 建立用户画像与会话持久化模型"
```

### 任务 3：实现提问策略和最小信息集判断

**文件：**
- 创建：`backend/app/services/question_strategy.py`
- 修改：`backend/app/schemas/trip_session.py`
- 创建：`backend/tests/unit/test_question_strategy.py`

- [ ] **步骤 1：先写失败的提问策略测试**

```python
from app.services.question_strategy import choose_next_question


def test_mobility_priority_is_higher_than_budget():
    decision = choose_next_question(
        missing_slots=["budget", "mobility_options", "activity_intent"],
        question_history=[],
    )
    assert decision.question_goal == "mobility_options"


def test_no_question_when_minimum_info_ready():
    decision = choose_next_question(
        missing_slots=[],
        question_history=["time_scope", "mobility_options"],
    )
    assert decision.should_ask is False
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_question_strategy.py
```

预期：失败

- [ ] **步骤 3：实现提问优先级、去重和停止条件**

优先级应至少满足：

1. 时间范围
2. 出行方式
3. 活动偏好
4. 距离容忍度
5. 同行约束
6. 预算

- [ ] **步骤 4：重跑测试**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_question_strategy.py
```

预期：通过

- [ ] **步骤 5：提交提问策略**

```bash
git add backend/app/services/question_strategy.py backend/app/schemas/trip_session.py backend/tests/unit/test_question_strategy.py
git commit -m "feat: 实现渐进式提问策略"
```

### 任务 4：实现出行约束规划和候选方案生成

**文件：**
- 创建：`backend/app/services/mobility_planner.py`
- 创建：`backend/app/services/plan_generator.py`
- 创建：`backend/app/services/plan_ranker.py`
- 创建：`backend/tests/unit/test_mobility_planner.py`
- 创建：`backend/tests/unit/test_plan_generator.py`

- [ ] **步骤 1：先写失败测试，证明出行方式会改变推荐结果**

```python
from app.services.plan_generator import generate_candidate_plans


def test_walking_only_user_gets_nearby_plan():
    plans = generate_candidate_plans(
        preferred_mobility="walking",
        activity_intent="relaxed_walk",
        reachable_areas=["xuhui_local"],
    )
    assert plans[0].recommended_mobility == "walking"
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_mobility_planner.py backend/tests/unit/test_plan_generator.py
```

预期：失败

- [ ] **步骤 3：实现可达性评估和候选方案生成**

至少考虑：

- 单程时长
- 换乘次数
- 停车或接驳成本
- 体力负担
- 天气惩罚分

- [ ] **步骤 4：实现候选方案排序**

排序应综合：

- 出行方式适配度
- 天气适配度
- POI 可行性
- 用户偏好匹配度

- [ ] **步骤 5：重跑测试**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_mobility_planner.py backend/tests/unit/test_plan_generator.py
```

预期：通过

- [ ] **步骤 6：提交规划模块**

```bash
git add backend/app/services backend/tests/unit/test_mobility_planner.py backend/tests/unit/test_plan_generator.py
git commit -m "feat: 实现出行约束规划与候选方案生成"
```

### 任务 5：接入 OpenAI Agents SDK 主控 Agent 与 Tools

**文件：**
- 创建：`backend/app/agent/context.py`
- 创建：`backend/app/agent/instructions.py`
- 创建：`backend/app/agent/travel_agent.py`
- 创建：`backend/app/agent/runner.py`
- 创建：`backend/app/tools/profile_tools.py`
- 创建：`backend/app/tools/session_tools.py`
- 创建：`backend/app/tools/weather_tools.py`
- 创建：`backend/app/tools/mobility_tools.py`
- 创建：`backend/app/tools/poi_tools.py`
- 创建：`backend/app/tools/navigation_tools.py`
- 创建：`backend/tests/integration/test_travel_agent_runner.py`

- [ ] **步骤 1：先写失败的集成测试，验证主控 Agent 会优先追问出行方式**

```python
from app.agent.runner import run_travel_agent


async def test_agent_asks_mobility_for_vague_request():
    result = await run_travel_agent(
        message="周末想出去逛逛",
        user_id="u1",
        session_id="s1",
    )
    assert result.kind == "question"
    assert result.question_goal == "mobility_options"
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd backend
uv run pytest backend/tests/integration/test_travel_agent_runner.py
```

预期：失败

- [ ] **步骤 3：实现 RunContext 和主控 Agent**

主控 Agent 应绑定：

- 用户画像仓储
- 会话仓储
- 提问策略服务
- 候选方案服务
- provider 实现

- [ ] **步骤 4：把 Python 函数包装成 function tools**

至少包括：

- 读取画像
- 读取会话
- 记录用户补充信息
- 查询天气
- 查询路线 / 通勤
- 搜索或校验 POI
- 生成导航链接

- [ ] **步骤 5：实现主控运行入口**

应当做到：

- 接收消息
- 读取状态
- 调用 Agent
- 落库
- 返回结构化结果给 API 层

- [ ] **步骤 6：重跑集成测试**

运行：

```bash
cd backend
uv run pytest backend/tests/integration/test_travel_agent_runner.py
```

预期：通过

- [ ] **步骤 7：提交 Agent 运行时**

```bash
git add backend/app/agent backend/app/tools backend/tests/integration/test_travel_agent_runner.py
git commit -m "feat: 接入 OpenAI Agents SDK 主控 Agent"
```

### 任务 6：实现 Provider 抽象和 mock / fallback 能力

**文件：**
- 创建：`backend/app/providers/weather.py`
- 创建：`backend/app/providers/mobility.py`
- 创建：`backend/app/providers/poi.py`
- 创建：`backend/app/providers/navigation.py`
- 创建：`backend/tests/integration/test_provider_fallbacks.py`

- [ ] **步骤 1：先写失败的 provider 降级测试**

```python
from app.providers.weather import MockWeatherProvider


def test_mock_weather_provider_returns_normalized_shape():
    provider = MockWeatherProvider()
    result = provider.get_forecast("shanghai", "2026-03-21")
    assert "summary" in result
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd backend
uv run pytest backend/tests/integration/test_provider_fallbacks.py
```

预期：失败

- [ ] **步骤 3：实现统一 provider 接口和 mock provider**

要求：

- 返回结构统一
- 业务层不感知具体厂商
- provider 失败时能优雅降级

- [ ] **步骤 4：补上真实 provider 的占位实现**

至少通过环境变量切换：

- mock
- live

- [ ] **步骤 5：重跑测试**

运行：

```bash
cd backend
uv run pytest backend/tests/integration/test_provider_fallbacks.py
```

预期：通过

- [ ] **步骤 6：提交 provider 层**

```bash
git add backend/app/providers backend/tests/integration/test_provider_fallbacks.py
git commit -m "feat: 实现 provider 抽象与降级能力"
```

### 任务 7：实现聊天 API 和确认动作 API

**文件：**
- 创建：`backend/app/api/chat.py`
- 创建：`backend/app/api/actions.py`
- 修改：`backend/app/main.py`

- [ ] **步骤 1：先写失败的 API 测试**

可以使用 `httpx.AsyncClient` 测试：

```python
async def test_chat_api_returns_question_payload(client):
    response = await client.post(
        "/api/chat",
        json={"user_id": "u1", "session_id": "s1", "message": "周末想出去逛逛"},
    )
    assert response.status_code == 200
    assert response.json()["kind"] in {"question", "plans"}
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd backend
uv run pytest backend/tests/integration/test_travel_agent_runner.py
```

预期：失败

- [ ] **步骤 3：实现聊天接口**

要求：

- 接收用户消息
- 调用 Agent runner
- 返回结构化 payload

- [ ] **步骤 4：实现确认后动作接口**

第一版至少支持：

- 基于选中方案生成导航链接
- 未确认时拒绝执行动作

- [ ] **步骤 5：补全测试并验证**

运行：

```bash
cd backend
uv run pytest backend/tests/integration
```

预期：通过

- [ ] **步骤 6：提交 API 层**

```bash
git add backend/app/api backend/app/main.py backend/tests/integration
git commit -m "feat: 提供聊天与确认动作接口"
```

### 任务 8：实现前端聊天界面和方案展示

**文件：**
- 创建：`frontend/src/components/chat-shell.tsx`
- 创建：`frontend/src/components/message-list.tsx`
- 创建：`frontend/src/components/chat-input.tsx`
- 创建：`frontend/src/components/plan-card.tsx`
- 创建：`frontend/src/components/status-badges.tsx`
- 创建：`frontend/src/lib/api.ts`
- 创建：`frontend/src/lib/types.ts`
- 修改：`frontend/src/App.tsx`
- 创建：`frontend/e2e/chat-planning.spec.ts`

- [ ] **步骤 1：先写失败的端到端测试**

```ts
import { test, expect } from "@playwright/test";

test("用户发出模糊请求后，界面显示追问", async ({ page }) => {
  await page.goto("/");
  await page.getByPlaceholder("说一句你想去做什么").fill("周末想出去逛逛");
  await page.getByRole("button", { name: "发送" }).click();
  await expect(page.getByText("这次更希望怎么出行")).toBeVisible();
});
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd frontend
pnpm playwright test e2e/chat-planning.spec.ts
```

预期：失败

- [ ] **步骤 3：实现聊天 UI**

最少包括：

- 消息流
- 输入框
- 选项按钮
- 推荐方案卡片
- 备选方案区域
- 已核实 / 待确认标签

- [ ] **步骤 4：接入后端 `/api/chat`**

要求：

- 发送用户消息
- 渲染结构化 question / plans payload
- 允许用户点击快捷选项继续对话

- [ ] **步骤 5：重跑 e2e 测试**

运行：

```bash
cd frontend
pnpm playwright test e2e/chat-planning.spec.ts
```

预期：通过

- [ ] **步骤 6：提交前端 UI**

```bash
git add frontend/src frontend/e2e
git commit -m "feat: 实现出行 Agent 聊天界面"
```

### 任务 9：实现画像回写和关键动作确认

**文件：**
- 创建：`backend/app/services/profile_writeback.py`
- 修改：`backend/app/agent/runner.py`
- 修改：`backend/app/api/actions.py`
- 创建：`backend/tests/unit/test_profile_writeback.py`

- [ ] **步骤 1：先写失败的画像回写测试**

```python
from app.services.profile_writeback import should_write_back_preference


def test_one_off_choice_should_not_write_back():
    result = should_write_back_preference(
        key="preferred_mobility",
        observations=["driving"],
        explicit=False,
    )
    assert result is False
```

- [ ] **步骤 2：运行测试，确认失败**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_profile_writeback.py
```

预期：失败

- [ ] **步骤 3：实现保守回写策略**

要求：

- 单次偶然选择不回写
- 明确表达或多次重复才回写

- [ ] **步骤 4：在动作接口中强制确认**

要求：

- 没有确认标记时拒绝执行
- 只对已选方案生成导航链接

- [ ] **步骤 5：重跑相关测试**

运行：

```bash
cd backend
uv run pytest backend/tests/unit/test_profile_writeback.py backend/tests/integration
```

预期：通过

- [ ] **步骤 6：提交回写与确认机制**

```bash
git add backend/app/services/profile_writeback.py backend/app/agent/runner.py backend/app/api/actions.py backend/tests/unit/test_profile_writeback.py
git commit -m "feat: 实现画像回写与确认机制"
```

### 任务 10：补全文档与整体验证

**文件：**
- 修改：`README.md`
- 修改：`.env.example`
- 修改：`frontend/e2e/chat-planning.spec.ts`

- [ ] **步骤 1：补全完整端到端场景测试**

至少覆盖：

- 模糊请求
- 一轮高价值追问
- 返回 2-3 个候选方案
- 选择方案
- 触发确认动作

- [ ] **步骤 2：运行后端完整测试**

运行：

```bash
cd backend
uv run pytest
```

预期：通过

- [ ] **步骤 3：运行前端 e2e**

运行：

```bash
cd frontend
pnpm playwright test
```

预期：通过

- [ ] **步骤 4：完善 README 和环境变量说明**

README 至少应包含：

- 前端启动方式
- 后端启动方式
- PostgreSQL 配置方式
- OpenAI API Key 配置方式
- mock / live provider 切换方式

- [ ] **步骤 5：提交 MVP 完成态**

```bash
git add README.md .env.example frontend/e2e
git commit -m "feat: 完成出行 Agent MVP 闭环"
```

## 四、推荐执行顺序

1. 任务 1
2. 任务 2
3. 任务 3
4. 任务 4
5. 任务 5
6. 任务 6
7. 任务 7
8. 任务 8
9. 任务 9
10. 任务 10

## 五、统一验证清单

- `cd backend && uv run pytest`
- `cd frontend && pnpm playwright test`
- `cd backend && uv run alembic upgrade head`

## 六、关键风险

- 如果把业务状态推进完全交给模型，行为会不稳定，测试也会变脆
- 如果过早接入真实地图和 POI 服务，会拖慢 MVP
- 如果前端一开始做太重，会偏离核心目标
- 如果画像回写过于激进，系统会显得“自以为是”

## 七、执行备注

- 若暂时没有真实 provider 凭证，可以先完成到任务 9，provider 保持 mock 模式
- 若工作区仍不是 git 仓库，执行时必须先初始化 git
- 如果后续需要扩展成多 Agent，可以在主控 Agent 稳定后再引入 handoff 或 specialist agents
