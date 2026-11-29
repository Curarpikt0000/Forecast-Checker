# Forecast Checker 2 — 本对话专版（DeepSeek 驱动）

> 会话来源：Telegram「家庭工作Group」本对话（2026-11-28 建档）
> 目录：`/Users/chaojin/hermesagent/Forecast-Checker-2`
> 上游原型：`Curarpikt0000/Forecast-Checker`（claude-sonnet-5-5 驱动，数据止于 2026-10-31）
> 本项目：`Curarpikt0000/Forecast-Checker-2`（private，干净历史）
> 同内容手册：`docs/PROJECT-PROFILE.md`

## 全局规则
> `/Users/chaojin/Antigravity Projects/Generalrule/antigravity/general-global-rule.md`
> 五阶段 workflow：EXPLORE → PLAN → EXECUTE → VERIFY → LEARN
> 每日上下文归档：`docs/context-log.md`（cron 02:05 自动追加）

## 项目定位
**灵媒 / 预言家 / 出体者 / 遥视者 / 模型预测者 内容汇总 dashboard**。
当前 **104 人 / 2078 条预言**，每人一张卡片 + 1-5★ 战绩 + 三层信息结构
（一句话 → 100-300 字 detail → 原始 source_url），呈现范式参照 Eco and Volatility Checker 的 KOL 部分。
另类预言类作 **民间预期 / 情绪传播度信号**，不与分析师 KOL 混同判断标准。
名册纪律：只增不减，每条锚 source_url，绝不编造。

## 模型（本版与上游的关键差异）
- 日增 / 回填 / 归档 cron 一律 **deepseek-flash**（provider=deepseek），不用 claude-sonnet-5-5。
- ⚠️ **不要用 delegate_task 做采集**：本机子 agent 约 60 秒即被中断（日志 `session turn lease lost`），
  白跑且连带杀父会话。采集一律主 agent 自己 `web_search` + `web_extract`。
- 换更便宜模型的前提：prompt 里不得有任何与本文禁令冲突的「自愈」指令。上游 2026-10-03 用 Haiku
  试跑当天，prompt 里一句过期指令被照字面执行，Notion 被清到只剩 57 行。

## 坐标（禁止硬编码进脚本）
| 用途 | ID |
|---|---|
| Notion 原名册页（父页） | `3c047eb5-fd3c-802f-81e4-caa5c4ae9629` |
| Notion 原名册 DB（旧库） | `3c047eb5-fd3c-8181-b3fc-db5ade59e3b8` |
| 本项目 Notion 子页 | `42547eb5-fd3c-816c-aec9-eccefcaffb91` |
| 本项目名册 DB（新库） | `42547eb5-fd3c-81f3-bc24-f9ec4d05da2c` |

以上落在 `data/notion_ids.json`（gitignored）。脚本一律从该文件读。

## 环境前置（每个 shell 都要）
```bash
export SSL_CERT_FILE=/etc/ssl/cert.pem   # 本机 python 缺 CA，不加则所有 Notion API SSL 失败
```
`data/notion_ids.json` 的 `database_id` 指向**新库**；要写旧库时临时切到 `source_db`，写完还原
（`scripts/add_video_people.sh` 是范例）。

## 目录结构
```
AGENTS.md          # 本文件
CLAUDE.md          # -> AGENTS.md 软链
data/              # 名册 + backfill 内容 + data/README 数据字典
scripts/           # 运行脚本（含 publish2.sh 一条龙）
dashboard/         # dashboard 产物（根 index.html 是发布入口副本）
docs/              # context-log.md、PROJECT-PROFILE.md
scratch/           # 临时（gitignore 排除）
self-skill/        # 上游导出的机制技能副本
```

## 流水线顺序（不可调换）
```
merge_backfill.py → apply_p4_verdicts.py → apply_p5_realdates.py
                  → compute_ratings.py → build_dashboard.py
```
一条龙：`bash scripts/publish2.sh`（含 cp 到根 `index.html`、红线扫描、git commit/push）。
**merge 从源文件重建 SSOT，不认识 `verified` / `rating` / `date_status`，会直接覆盖**；
手动重跑 merge 后后面三步必须补跑。

## ★ 本项目特有：batch_ssot_recovered.json
上游 `data/batch_daily.json`（约 1457 条历史日增）被 gitignore、公网仓库从未跟踪。缺它时
merge 重建只有 608 条 → 被防回退门禁拦下。本项目的解法：从 SSOT 反推生成
`data/batch_ssot_recovered.json`（104 人 / 2078 条快照）挂进 `_MERGE_APPEND`。
**它是 merge 的输入源之一，不可删、不可手工编辑。**

## ⚠️ 字段语义：`quote` 是中文译文，`quote_en` 才是原话（2026-08-22 Chao 拍板方案 B）
- **要引用原话 / 核对 source_url 页面 → 读 `quote_en`**，不要读 `quote`（机器译文，逐字引用对不上）。
- 无 `quote_en` 的条目 = `quote` 本来就是中文原话。源语言含英/西/印尼/俄语。
- 脚本：`scripts/translate_quotes.py`（主）+ `translate_quotes_multilang.py`（补漏非英文）。
- ★ **只改 batch 源文件，绝不改 `backfill_full.json`**（派生产物，会被静默覆盖）。

## 「最新言论」按实际发表日分档，不是抓取日
用 `predictions[].date`（发表日）而非 `collected_on`（入库日），分档为月粒度。
**发表日查不到的绝不用 collected_on 顶替**，留空标 `date_status=unverified`。

## ⚠️ 新增 batch 文件必须进 `_MERGE_APPEND` 白名单
不在该元组的文件会**整体覆盖**同 id 记录（= 删掉此人原有全部预言）。给已有人物追加内容的文件
一律加白名单，且插在 `batch_daily.json` **之前**。加载列表与 `_MERGE_APPEND` 两处都要加，缺一不可。

## 三道静默门禁（都 exit 0，看不出异常）
1. **人工应验判定写进 batch 源文件 = 白写**。唯一落点 `data/p4_verdict_*.json`，按
   `(person_id, 归一化 summary)` 精确匹配。schema 猜错会被**静默忽略**（不报错不警告），
   写完必须回查 SSOT 的 `verified` 实际值。
2. **`FC_ALLOW_SHRINK` 防回退**：人数/条数减少即 `sys.exit(2)`。有意删除才设 `FC_ALLOW_SHRINK=1`。
   原因和解法全打在 **stderr**，禁用 `>/dev/null 2>&1` 跑流水线。
3. **`_YR_RE` 不认 19xx/24xx**，`target_year` 为空是常态（全库约 43 条），不是 bug，别为单人改。

## 星级评分口径（Chao 2026-08-24 拍板，未变）
- `compute_ratings.py`：Wilson 95% 置信下界排序 → 在**已评级群体内按百分位**定星
  （前10%=5★ / 10-30%=4★ / 30-60%=3★ / 60-85%=2★ / 其余1★）。
- 不用绝对切点；同时吃「应验绝对值」与「百分比」；hits=0 排序键为 `(lb, -n if hits==0 else 0)`。
- 只判**已到期**的预言；`judged < 3` 标 `rating_provisional`（前端显示「暂定」灰色）。
- 判定三档 `hit` / `miss` / `unclear`，表述模糊的一律 unclear，**不强判**。

## ⛔ 永久禁令
- **永不运行 `scripts/sync_notion_full.py`**：先 archive 全库再全量重写，抹掉人工评分
  （2026-10-03 事故：Notion 只剩 57 行）。对账红了只准 `add_person_to_notion.py <id…>`
  （补建）/ `--update <id…>`（改属性）。
- 绝不用被 `ANONYMIZED_` 污染的人名去搜索 → 立即停跑并报告，先在 Notion 改回真名。
- 个人仓绝不进内网标识 / 密钥 / Notion 坐标。
- `add_person_to_notion.py` 已加 flock 独占锁（`scripts/.notion_write.lock`）：
  两个进程并发灌库会撞出同名重复行（2026-11-28 实际撞出 10 条），第二个进程会直接退出。

## 发布（本机重建，与上游不同）
上游 `publish.sh` / `publish_vibe.sh` / `public_push_gate.sh` 含内网标识，公网仓库没有；
本版用 `scripts/publish2.sh` 替代：merge → 判定 → 真日 → 星级 → build → cp 根 `index.html`
→ 红线扫描 → commit/push。**没有 Cloudflare 段**（本机无 `CLOUDFLARE_API_TOKEN`），
也没有内网 monorepo / vibe 段（本机不接内部环境）。
公网入口：暂无（旧 GitHub Pages 因账号风控 404）。仓库与本地 HTML 是交付物。
验证发布看 `publish2.sh` 末行 `OK <时间> 人 <N> <M>` 与 `remote: <sha>`。

## cron（3 个，全部 deepseek-flash）
| ID | 时间 JST | 干什么 |
|---|---|---|
| `d52b5772ca65` | 13:20 每日 | 日增：轮转 20 位在世者，抓 7 天内新预言 → `batch_daily.json` |
| `80a945351288` | 每 2h × 6 轮 | 11 月缺口回填 2026-11-01~11-28，每次 20 人 → `batch_nov_backfill.json` |
| `cc58f813f15c` | 02:05 每日 | 上下文归档追加 `docs/context-log.md`（deliver=local 静默） |

两个采集 job 写不同文件，避免并发覆盖同一 batch。

## 数据字典与文档
- `data/README.md`：每个数据文件的来源 / 抓取方式 / 口径 / 拉取日。
- `HANDOVER.md`（上游 45KB，数字已过时、机制仍有效）｜`SETUP.md`（接手清单）
- `self-skill/forecast-checker-pipeline/SKILL.md`（机制纪律）｜`docs/PROJECT-PROFILE.md`（本手册）

## 已知隐患
- 4 人 `alive=None`（Gilliland / Rense / Salla / Rosicrucian），alive 判定缺口。
- 根 `index.html` 11.3MB 单文件，每天提交会让仓库膨胀（上游知情接受，未改）。
- `docs/context-log.md` 从上游继承（76KB），只追加不重写。
- 剩余未到期预言到期后需滚动判定（cron 可按 target_date 挑出，尚未实现）。

## 待办进度
- [x] 骨架 + 新 repo + Notion 子页/新库（104 行）
- [x] 名册 104 人 / 2078 条，dashboard 构建通过
- [x] 应验判定 45 hit / 71 miss / 131 unclear / 1818 pending
- [x] 视频来源新增 2 人（Silvia Suryodaya 11 条 / Darryl Anka 2 条），新旧两库均已写入
- [x] 修复并发灌库重复行问题（flock 锁）
- [ ] 11 月缺口回填（cron 每 2 小时一轮，共 6 轮）
- [ ] 公网入口方案待定
- [ ] 到期预言滚动判定自动化
