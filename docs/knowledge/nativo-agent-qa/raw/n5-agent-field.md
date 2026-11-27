# N5 Native-ai-organ · Agent Field Guide F1-F6（蒸馏快照）

> 源：`agent.sagegogo.com/agent-field/`（公开站），源仓 mas_router_method@962e064
> 性质：P0 蒸馏摘要；六单元全量见公开站页面。

## 六单元

- F1 决策杠杆序：from-zero 九步序全景；先 eval 与数据契约、再工具 ports、再 loop 与预算、最后 prompt；四个被纠正的顺序。
- F2 评估纪律：eval set is the spec；两级测试（test 验代码 / eval 验判断）；recipe-quality 门槛；分层归因（eval→data→tool→prompt）；基线机制。
- F3 失败图鉴：六事故→六类失败模式；ANB 七阶段/七检查；机制可信≠产出可用；linkdigest 全绿不可用样本。
- F4 编排实证：capability-graph 解剖（20 节点 / 实测 15 路由 / grounded answer 契约 / 150 例评测 rubric 均分 0.99）。
- F5 过程序：native-agent-dev 六阶段门禁流（clarify→spec→tickets→build→eval→release）；tracer bullet；eval set 硬门。
- F6 工程纪律：单向依赖；seed 单一来源；ports not clients；失败即值；schema 边界；SDK 反直觉配置三则；allow-list 静默 no-op；ADR 精选六篇。
