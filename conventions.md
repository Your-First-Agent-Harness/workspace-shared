# 共用约定(四个克隆项目强制)

## 1. 净室规则

1. **不复制原码**:研究笔记只记录行为、数据形状、接口契约;引用上游单段代码不超过 10 行且仅用于说明,实现时不得并排对照原文,按笔记重写。
2. **commit pin**:研究对象固定到一个 release tag/SHA(见各项目 `THIRD_PARTY_NOTICES.md`),不追踪浮动分支。
3. **署名保留**:保留上游名称、版权声明、许可全文引用,以及依赖的 SBOM-lite 清单(依赖名 + 许可)。
4. **商标隔离**:目录名 `*-clone` 仅是学习标签;包名、二进制名、用户可见文案只允许使用原创代号(`harness-ts` / `harness-py` / `harness-rs` / `termblock`)。
5. **AI 辅助边界**:不得把上游源码粘贴进任何 LLM 提示;AI 只能基于自己的研究笔记和自己的代码工作,每日日志记录 AI 使用情况。
6. **source-available / copyleft 情形**:Warp 上游为 AGPL-3.0(warpui 两个 crate 为 MIT)。termblock 采用 AGPL-3.0 发布;只做行为与接口学习,不复制代码。GPL 系参照项目(Zed)只可借鉴思路,不可搬代码,避免许可传染。
7. 自有代码许可:harness-ts / harness-py 用 MIT;harness-rs 用 Apache-2.0(与上游对齐);termblock 用 AGPL-3.0。

## 2. 测试与质量基线

- **mock-first**:把 chat completions 的 SSE/JSON 报文录制成 fixture 放 `tests/fixtures/`,CI 零网络、零 key 可跑;真实 API 冒烟用 env 开关,仅在里程碑手动执行,路线图中标注 `(LIVE, gated on env)`。
- 覆盖率:D28 前核心模块行覆盖率 ≥ 80%。
- Rust 额外门禁:`cargo clippy --all-targets -- -D warnings` 零告警 + `cargo fmt --all -- --check`。
- Python 额外门禁:`ruff check src` + `mypy src` 零告警。
- 每个项目必须有故障注入测试组:API 429/超时、工具非零退出、写文件越界、进程被杀后的恢复。

## 3. 统一模型接入

- 四个项目全部走 OpenAI 兼容 **chat completions + SSE**,只读三个环境变量:
  - `HARNESS_BASE_URL`、`HARNESS_API_KEY`、`HARNESS_MODEL`(见根 `.env.example`)
- Codex 复刻只实现 `chat` wire,`responses` wire 列为 stretch。
- 日志与 trace 必须对 API key、Authorization 头脱敏;`.env` 永不入库。

## 4. 命名与提交

- 提交信息:`type(scope): subject`,scope 取项目代号(`ts`/`py`/`rs`/`tb`),例:`feat(rs): add rollout jsonl writer`。
- 分支:`main` 保护;每个项目在自己目录内开发,不跨目录改代码。
- 每个项目 D30 打 `v0.1.0` tag。

## 5. 节奏纪律

- 每天结束必须产出:`logs/dNN.md` + 一条绿色验收命令证据。
- 连续两天验收不过 → 启用该项目路线图尾部的预定义裁剪清单,不挤占后续天数。
- 项目之间留 2 天缓冲:补天数、归档笔记、预装下一技术栈工具链。
