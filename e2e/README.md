# 通用 e2e 夹具(四个项目 D29 共用同一任务形态)

夹具在系统临时目录脚本化生成,**不进仓库**;本目录只保存夹具的"样板文件"和构造说明。

## 构造步骤

```bash
TMP=$(mktemp -d)/task-repo
mkdir -p "$TMP" && cd "$TMP"
git init -q && git config user.email t@t && git config user.name t
# 1. 放入有明确 bug 的函数(复制 fixtures/buggy_math.py → math_utils.py)
# 2. 放入失败测试(复制 fixtures/test_math_utils.py)
# 3. 放入任务说明(复制 fixtures/ISSUE.md)
git add -A && git commit -qm "fixture: failing task repo"
```

## 任务(轮次上限 15)

让 agent:读 `ISSUE.md` → 定位并修复 bug → 跑测试至绿 → `git commit`。

## 各项目入口与断言

| 项目 | 入口(示意,以各自路线图为准) | 关键断言 |
|---|---|---|
| harness-ts | `bun run src/index.ts run --task-file ISSUE.md --workdir $TMP` | trace 含 read/edit/bash 与权限事件;会话可 resume;提交存在 |
| harness-py | `uv run harness-py run --task-file ISSUE.md --workdir $TMP` | event.jsonl 含成对 Action/Observation;状态机过 RUNNING→FINISHED;重放等价 |
| harness-rs | `cargo run -p harness-rs-exec -- --jsonl` 驱动 | rollout 可 resume;审批策略全命中;JSONL 协议序列合法 |
| termblock | headless agent 子命令(CI)+ TUI 手动一遍 | Block 日志含审批/diff;提交存在;重启后会话可恢复 |

通过标准:录制 fixture 100% 离线通过 + 每项目一次 LIVE 冒烟并记录用量;零权限绕过;中途 kill 后 resume 能续跑(各有专测)。
