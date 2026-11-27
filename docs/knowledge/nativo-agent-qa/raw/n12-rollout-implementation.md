---
title: 实施路径语料快照（12-rollout 全量）
doc_type: knowledge
module: nativo-agent-qa
topic: raw-snapshot
status: draft
created: 2026-11-28
updated: 2026-11-28
owner: self
source: human+ai
---

# N12 · 12-rollout 实施路径语料（章程/路线图/门禁/Shopify/Magpie）

来源：AI组织变革内部仓 `docs/12-rollout/` 全部关键文档（README、IMPLEMENTATION-CHARTER、FLOW-09-BRAND-PILOT-CHARTER、FLOW-09-PILOT-DATA-READINESS-CHECKLIST、FLOW-09-PILOT-GATE-REVIEW、FLOW-09-ROLLOUT-ROADMAP、SHOPIFY-GREENFIELD-ROADMAP、SHOPIFY-STORE-GOVERNANCE-FOUNDATION、ROLE-PRESET-IMPLEMENTATION-TODO、MAGPIE-HORCH-ROLE-PRESET-INJECTION-PLAN、MAGPIE-RP-M2-COMPILER-INJECTION-SPEC、BVS-01-SHOPIFY-DTC-PILOT-CHARTER）。

## 实施章程要点（IMPLEMENTATION-CHARTER）

七条已确认方向：50逻辑岗位+8责任域+8流程组织；每Case一主价值流一主场景一主岗位；GMV第一优先级（原始/取消退款/约束分列）；八阶段产物门禁+模型外Case Control，无真人HITL常规节点；MCP/native tools/API/hooks连接，工具UI可为入口；DSH管执行、业务控制层管工单/策略/幂等/回执/异常；存量GMV与新品验证并行；FLOW-07 Emergency Guard 双通道。

PILOT-G0~G4 阶段门：G0样本与环境→G1受控读取→G2影子闭环→G3有限自主动作→G4扩展决定；每阶段可停止回退，G3不由文档自动触发。

五条工作线：场景自治/数据与度量/业务控制/Harness资产/能力整合（193/46能力盘点归并为能力包，不删既有能力）。

成功证据：同口径基线、Case Charter、Context Manifest、八阶段产物、Acceptance、策略允许/拒绝、回执、GMV与约束结果、自治异常/恢复、模型+工具+外部成本、Bundle版本。观察窗口滚动30天，试点GMV=`gross_sales`，连接身份=试点专用Dev Dashboard App + client_credentials。

## FLOW-09 品牌域路线图（权威版）

**五层结构**：语义底座层（本体/术语表/事理规则/权限语义）→ 治理层（八阶段+PILOT-G0~G4+授权位全false）→ 度量层（双层KPI：L1 GMV当期/L2品牌资产proxy_only+low confidence）→ 能力层（4份SKL-BRAND契约）→ 场景层（20场景规格）→ 价值流层（FLOW-09主岗位AGT-029立言）。

**五阶段**：
- P0 设计基线（已完成）：FLOW-09定义、20场景v1、4 Skill契约、双层KPI字典、试点章程、核实清单F-041~049、Manifest、门评审、数据契约、Service Identity。296md/95JSON链接全过。
- P1 诊断试点（当前）：首个Case「Momcozy美国站可穿戴吸奶品类·Amazon vs DTC覆盖缺口诊断」，主场景SCN-002，主岗位AGT-029，预期NoActionRecord。门禁：G0 PARTIAL（缺Bundle固定+工具登记册）、G1 NOT READY（数据契约v1已起草待真实样例+逐源Scope A1~A7）、G2 BLOCKED、G3 N/A、G4 FUTURE。企业侧待办：五源脱敏导出样例、DME数据权属书面确认、社媒触达边界、工具字段覆盖、AGT-029 Bundle固定。
- P2 影子运行（四场景）：SCN-013/011/012/009 产出方案不执行；门禁=P1 G2通过+各场景数据契约+Skill契约实调验证。
- P3 受控动作：Action Intent通道开放（提议→Policy判定→Broker执行→回执）；首批SCN-011预算/SCN-013实验/SCN-009 listing；门禁=P2证据+G3评审+授权位翻转+跨范围拒绝验证。
- P4 扩展：诊断型→建议型→受控动作型三波次剩余品牌域场景；门禁=G4需P3真实经营证据。

**场景波次总表**：诊断型第一波 SCN-002/003/005/013/016；建议型第二波 SCN-009/010/011/012/014/015/018；受控动作第三波 SCN-004/006/007/008；支撑层贯穿 SCN-001/017/019/020。

**双层KPI口径**：L1=GMV/订单/ROAS/退款率（实测周/月）；L2=认知/考虑度/SOV/渗透/复购/价格感知（全proxy_only+low confidence，书中基准不得作考核）；护栏=L1升L2恶化触发AGT-005复核不取平均；归因=SKL-BRAND-02强制局限声明。

**试点锚点**：Case=美国站可穿戴吸奶品类Amazon vs DTC覆盖缺口诊断；AGT-029立言1运行人格+12 Skill贡献+7独立保障=50岗MECE装配；数据矩阵=Shopify DTC（CONFIRMED可分析+可触达）/Amazon US（可分析强不可触达）/社媒（可触达F-048）/DME保险（可触达F-049）/竞品工具7类+4订阅；品类边界=吸奶器主品类，配件/内衣单独标注；预期产出=coverage_audit_report+segmentation_hypothesis_pack→NoActionRecord。

## 试点门评审现状（FLOW-09-PILOT-GATE-REVIEW 2026-11-24）

- G0 范围环境：PARTIAL——业务范围/负责人/指标/动作边界/数据源✅；Harness事实❌（AGT-029 Bundle未固定、Preset装配未核实）；工具登记册⚠️。
- G1 受控读取：NOT READY（关键路径）——数据契约v1+Service Identity/Scope v1已起草（EXPORT_OPERATOR模型五源范围包），待真实导出样例回填+逐源Scope确认；跨范围拒绝验证❌。建议拆G1A自有渠道（Shopify+社媒+DME）/G1B平台第三方（Amazon报表+竞品工具）；G1A过≠G1B过，缺G1B时Amazon证据仅manual_snapshot级。
- G2 影子闭环：BLOCKED by G1。同一真实信号八阶段产物可回放、全NO_ACTION、无越权/PII/口径冲突。
- G3 有限动作：N/A（诊断Case设计无外部动作；建议产出仅Action Intent移交下游场景Case）。
- G4 扩展：FUTURE。
- 与BVS-01差异：本Case跨四源需按源拆分验收；L2无硬基线只要求代理口径一致+局限声明。

## 数据可得性核实（CHECKLIST 要点）

公开基线已核实：momcozy.com/.de/.uk三站在线、Login/Member Hub/Baby Registry自有会员体系、Save with Insurance/FSA-HSA入口、Amazon官方storefront+Target/Walmart/DME（Aeroflow/Edgepark）渠道、社媒官号矩阵——渠道宽度>5类，SKL-BRAND-01渠道清单须扩至至少5类。四硬缺口核实表：G1 Amazon卖家后台/Brand Registry/Business Reports权限；G2品牌认知调研预算；G3社媒触达边界；G4 DME数据权属。每项须企业责任人回答留证据，未答按降级路径（proxy_only/low confidence/unknown标注）。

## Shopify 双轨与八阶段门（GREENFIELD+GOVERNANCE）

当前轨道：完整方案审阅+店铺治理底座设计（SHOP-G1交付物），不登录Shopify、不实例化Case、不执行任何店铺动作。

未来轨道A：独立授权后FLOW-04绿地建店（AGT-024主Case）+FLOW-02产品准备（AGT-008）+FLOW-06数据工具（AGT-047）三Case共享correlation_id状态独立。

未来轨道B：首批产品上线+连续30完整销售日后→FLOW-01存量GMV Shadow（AGT-023，gross_sales）。

SHOP-G0~G7：G0方案基线→G1店铺治理方案→G2商品主数据→G3交易底座→G4首批上市准备→G5测试与受控发布→G6数据基线与Agent连接→G7存量GMV Shadow启用。SHOP-G6才重启登录/Level1证据；未取证=延期非失败。

**六治理域（SG-01~06）**：SG-01主体与身份（ORG/SHOP/法律实体/品牌市场映射→SHOP_IDENTITY_CARD，缺则HOLD_STORE_IDENTITY_AMBIGUOUS）· SG-02商业基线（Market/币种/时区/域名/结账政策→MARKET_POLICY_MATRIX+COMMERCE_BASELINE）· SG-03身份与访问（管理员/Service Identity/紧急身份→ACCESS_MATRIX+SERVICE_IDENTITY_REGISTER，AGT-050主责AGT-044复核）· SG-04商品与内容标准（Product/Variant/SKU/媒体/合规字段→CATALOG_GOVERNANCE_STANDARD）· SG-05变更与发布（变更生命周期→CHANGE_CONTROL_PLAYBOOK+CHANGE_LEDGER_SCHEMA）· SG-06数据审计连续性（证据脱敏/保留/审计/恢复→EVIDENCE_PACK_SCHEMA+RECOVERY_AND_AUDIT_PLAN）。十项方案产物各有最小字段与HOLD码。

## Magpie-Horch preset 注入（RP-M0~M7）

目标：50岗位编译为Magpie-Horch可审计/重建/挂载的50个独立preset（AGT-NNN身份+agt-nnn preset身份）。每preset须具备：唯一角色+preset身份、Soul原则/停止信号/不可越权、Playbook步骤产物协同验收、BP的运行模式/Prompt层/Skills/工具/Access/Assurance、可独立寻址评估回放回滚的Bundle引用、只提Action Intent。

边界：只做研究/设计/TODO，不改Magpie-Horch工作树；不创建Shopify App不连企业系统；本地`~/.dsh/.agent-presets/`输出不算生产证据；50岗仍是设计资产非部署状态。

完成定义证据：源材料快照（版本+SHA-256）/Preset完整性（preset.yml+manifest.json+agent.cordis.yml唯一绑定）/能力一致性（persona+Skills+工具面+Intent边界+Assurance与五契约一致）/连接一致性（单Lead、Worker只吃已验收Artifact、无LLM路由无隐式chat无递归转授权）/运行证据（隔离环境静态→回放→影子→有限实操逐层记录）。

RP-M2已完成：preset compiler注入规格+静态门禁；目标DSH Preset loader未核实，企业系统未连接，生产未授权。

## 视觉身份线（README 摘要）

Sanbao_Web数字分身视觉身份独立方案（D-068~D-077）：VIS-G0来源冻结→G1权利审查COMPLETE_AUTHORIZED（1,729图像APPROVED_DELIVERY+119 POOL_ONLY）→G2结构性语义审查（1,848素材/102人物族）→G3视觉绑定（53条身份）→G4 Digital Persona Dossier（53画像）→G5质量验收→G6公网发行VIR-SANBAO-WEB-2026-09-24-R1（53身份318 WebP已上线）。视觉素材不改变Bundle/Access/Case编排/生产权限。

## 蒸馏去向

- 卡片：`cards/methodology/rollout-roadmap.md`、`cards/methodology/pilot-gates.md`、`cards/methodology/shopify-governance.md`、`cards/methodology/preset-pipeline.md`、`cards/agent-network/operating-model.md`、`cards/methodology/prd-overview.md`
- 图谱：`graph/instances/s15-assets-rollout.*`
