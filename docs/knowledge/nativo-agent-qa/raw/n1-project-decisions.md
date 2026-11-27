# N1 AI组织变革 · 项目决策与设计树（蒸馏快照）

> 源：`/Users/pray/project/Sage_hub/AI组织变革/docs/00-project/`（DECISIONS.md / DESIGN-TREE.md / STATUS.md）
> 性质：P0 蒸馏摘要，非全文快照；P1 按 UPDATING.md 补全量。

## 核心决策（D-020~D-053 摘录）

- D-020：50 表示逻辑 AI 岗位分身与责任契约；每张紧耦合场景工单只运行一个 Case Agent、绑定一个主岗位人格并按需加载 Skills，不采用 LLM 多 Agent 路由或岗位 Agent 互聊。模型只提出 Action Intent，资产动作由模型外 Policy Gate 与 Execution Broker 控制。
- D-021：四平面组织视图——经营管理 5 + 业务运营 35 + 独立控制 5 + 数据与 Agent 平台 5。
- D-022/D-023：五份版本化契约（Business/Skill/Runtime/Access/Assurance）管理每个岗位；绑定为不可变 Role Release Bundle，七状态生命周期；不允许 AI 自发布。
- D-024：全部 8 条价值流和当前 20 个候选场景使用统一八阶段、产物驱动、门禁推进的协同协议。
- D-025：每张 Case 只绑定一条主价值流和一个主场景；跨价值流信号拆成共享 correlation_id、状态独立且只引用已验收 Stage Artifact 的 Case。
- D-026：FLOW-07 在已发布确定性规则命中且唯一 Case 绑定成立时，由模型外 Emergency Guard 经 Policy Gate、原子建单 Outbox 和 Execution Broker 执行固定的最小保护动作；建单前歧义只记录 Pre-Case Exception，不得跳过八阶段或执行恢复/扩大性动作。
- D-053：50 个岗位均成为可独立寻址的数字分身：每个岗位有独立 Soul Contract、Role Playbook 和 DSH Preset Blueprint；可独立处理边界清晰任务，也可由模型外 Case Control 以 Lead/Worker 受控组队；Worker 只通过已验收 ArtifactEnvelope 交接，Lead 持有 Case 结果责任。
- D-050~D-052：目标 Shopify 为空白新店；当前只交付方案门户与店铺治理底座方案；方案已授权公开发布到 GitHub/GitHub Pages。

## 边界

方案设计 ≠ 已批准裁员、生产动作或已验证经营承诺。
