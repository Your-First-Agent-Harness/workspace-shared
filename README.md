# workspace-shared

四个 Agent Harness 克隆项目共用的工作区级资料:规则、文档模板与统一结业考题。不属于任何单个项目,独立成仓维护,避免在四个项目里复制出不同步的副本。

## 目录结构

```
shared/
├── conventions.md            # 共用约定:净室规则、质量基线、模型接入、提交规范、节奏纪律
├── templates/
│   ├── research-note-template.md   # 源码研究笔记模板
│   ├── roadmap-template.md         # 30 天路线图模板
│   └── daily-log-template.md       # 每日开发日志模板
└── e2e/
    ├── README.md             # D29 通用 e2e 夹具说明(各项目入口与断言)
    └── fixtures/             # 统一考题:含 bug 的 median() + 失败测试 + ISSUE.md
        ├── ISSUE.md
        ├── buggy_math.py
        └── test_math_utils.py
```

## 配套项目仓库(同组织)

| 项目 | 仓库 | 技术栈 |
|---|---|---|
| harness-ts | [opencode-clone](https://github.com/Your-First-Agent-Harness/opencode-clone) | TypeScript + Bun |
| harness-py | [openhands-clone](https://github.com/Your-First-Agent-Harness/openhands-clone) | Python / uv |
| harness-rs | [codexcli-clone](https://github.com/Your-First-Agent-Harness/codexcli-clone) | Rust workspace |
| termblock | [warp-clone](https://github.com/Your-First-Agent-Harness/warp-clone) | Rust |

## 使用方式

- 新项目从 `templates/` 复制模板起步;`conventions.md` 的规则对四个项目强制生效。
- 模型接入统一读取 `HARNESS_BASE_URL` / `HARNESS_API_KEY` / `HARNESS_MODEL` 三个环境变量,默认测试全部 mock 离线可跑。
- 每个项目的 D29 用 `e2e/` 中的同一任务验收,以横向对比四种技术栈的完成度。
