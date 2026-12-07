# evals/ — 评测题库（按《Agent 专家指南》结构）

每个被评测对象一个子目录：

```
evals/<name>/
  cases/<case-id>/
    input.md    # 原始输入 + 需要的上下文
    great.md    # 满分参考输出
    notes.md    # 为什么这版算好
  grader.md     # 3–6 道 PASS/FAIL 判断题（对应真实翻车点），从严打分
  results/      # 每次跑测的成绩汇总 <date>.md
  log.md        # 迭代日志：改了什么、通过率变化
```

规则：至少 1/3 高难度案例（含真实翻车例）；隐藏 ~5 个盲测案例不参与调优；
裁判用不同于干活模型的模型；同一案例连跑 3 遍看波动。
