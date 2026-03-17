# 出行 Agent Agents Runtime 重构计划

> **给执行型 Agent：** 在当前会话中直接执行本计划。由于用户已明确要求当前阶段先忽略测试，先以功能重构和最小验证为主。

**目标：** 把当前“规则引擎伪装成 agent”的运行时重构为真正由 OpenAI Agents SDK 主控决策的聊天式出行 Agent。

**架构：** 保留 FastAPI、PostgreSQL、前端聊天壳和会话持久化，但把 `runner.py` 从硬编码的意图提取与提问决策器，改成“读取状态 -> 调用 Agents SDK -> 解析结构化输出 -> 回写会话”的模式。保留少量规则逻辑只做持久化、兜底和动作确认。

**技术栈：** Python、FastAPI、OpenAI Agents SDK、Pydantic、SQLAlchemy、PostgreSQL

---

### 任务 1：定义 Agent 结构化输出协议

**文件：**
- 创建：`backend/app/schemas/agent_payload.py`
- 修改：`backend/app/agent/instructions.py`

- [ ] 定义 agent 输出 schema，统一承载 `question` / `plans` / `conversation` / `action_suggestion`
- [ ] 在 instructions 里明确主控 agent 的职责、可用工具、输出约束

### 任务 2：把 tools 接到真实数据与 provider

**文件：**
- 修改：`backend/app/tools/profile_tools.py`
- 修改：`backend/app/tools/session_tools.py`
- 修改：`backend/app/tools/weather_tools.py`
- 修改：`backend/app/tools/mobility_tools.py`
- 修改：`backend/app/tools/poi_tools.py`
- 修改：`backend/app/tools/navigation_tools.py`

- [ ] 让 tools 从 repository / provider 读取真实上下文，而不是返回固定字面量
- [ ] 保留 mock provider，但通过 tool 调用真实 provider 抽象

### 任务 3：重写 runner 让 Agents SDK 真正参与决策

**文件：**
- 修改：`backend/app/agent/runner.py`
- 参考：`backend/app/agent/travel_agent.py`
- 参考：`backend/app/agent/context.py`

- [ ] 去掉硬编码的关键词决策主链路
- [ ] 调用 Agents SDK runtime，传入用户消息、会话状态、画像摘要
- [ ] 解析结构化输出并回写 `TripSession`
- [ ] 在需要时把 plan generator 退化为 tool 或兜底生成器，而不是主控决策器

### 任务 4：收口动作接口与前端兼容

**文件：**
- 修改：`backend/app/api/chat.py`
- 修改：`backend/app/api/actions.py`
- 只在必要时修改前端类型兼容文件

- [ ] 确保 chat API 返回格式对前端保持兼容
- [ ] 确保 navigation action 仍能基于 `selected_plan_id` 工作

### 任务 5：做最小可运行验证

**文件：**
- 不新增文件，直接运行命令验证

- [ ] 验证 Python 编译通过
- [ ] 验证一次完整会话：模糊输入 -> agent 追问 -> agent 给方案
- [ ] 验证导航动作仍然可用
