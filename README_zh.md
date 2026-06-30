# patch-verifier-mini

一个面向 verifier 评估的迷你 coding RL environment demo 脚手架。

[English](README.md)

## 目标

本仓库用于展示如何设计、验证和解释一个小型长程编码任务环境。它重点展示任务设计、verifier 设计、reward soundness、对抗检查、可复现工程流程，以及对当前局限的诚实说明。

## 当前阶段

当前处于 Phase 1：脚手架与规划阶段。仓库已经定义项目结构、协作流程和后续实现计划。当前版本尚未实现具体任务逻辑、verifier 逻辑、reward 逻辑、sandbox 执行或 benchmark 运行。

## 计划中的 Demo 形态

计划中的环境会要求 agent 修复一个小型 Python package。Verifier 会通过公开测试、隐藏测试、结构检查和对抗作弊检查来评估提交的 patch。

## 仓库结构

```text
patch-verifier-mini/
├── docs/
│   ├── assessment-plan.md
│   ├── phase-2-implementation-plan.md
│   ├── phase-3-submission-plan.md
│   └── workflow.md
├── envs/
│   └── patch_verifier_mini/
│       ├── README.md
│       ├── tasks/
│       ├── verifier/
│       ├── rewards/
│       └── sandbox/
├── tests/
│   ├── public/
│   ├── hidden/
│   └── adversarial/
├── reports/
└── .github/
    ├── ISSUE_TEMPLATE/
    └── pull_request_template.md
```

## 工作流

所有开发工作遵循 issue -> branch -> pull request -> review -> merge 流程，详见 `docs/workflow.md`。

## 阶段边界

Phase 1 完成标准是：仓库具备清晰计划、标准协作模板，以及用于后续实现阶段的分支和 PR 工作流。

## 许可证

本项目使用 MIT License。详见 `LICENSE`。
