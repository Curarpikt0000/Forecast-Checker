# Forecast-Checker-2 项目手册（本对话专版）

> 为什么在这里而不是 AGENTS.md：`AGENTS.md` 是 Hermes 的受保护 agent-instruction 文件，
> 写入需要用户在审批弹窗里显式确认。获批后本文内容合并进 `AGENTS.md`（并可软链 `CLAUDE.md`）。
> 建档：2026-11-28 ｜ 目录：`/Users/chaojin/hermesagent/Forecast-Checker-2`
> 上游：`Curarpikt0000/Forecast-Checker`（claude-sonnet-5-5，数据止于 2026-10-31）
> 本项目：`Curarpikt0000/Forecast-Checker-2`（private，干净历史）

## 定位
灵媒/预言家/出体者/遥视者/模型预测者的预言看板。**104 人 / 2078 条**，每人一卡 + 1-5★ 战绩 +
三层信息结构（一句话 → 100-300 字 detail → source_url）。呈现范式参照 Eco & Volatility Checker 的 KOL 部分。

## 模型
全部 cron 用 **deepseek-flash**（provider=deepseek）。替代上游的 claude-sonnet-5-5。

## 坐标（禁止硬编码进脚本）
| 用途 | ID |
|---|---|
| Notion 原名册页（父页） | `3c047eb5-fd3c-802f-81e4-caa5c4ae9629` |
| Notion 原名册 DB（旧库） | `3c047eb5-fd3c-8181-b3fc-db5ade59e3b8` |
| 本项目 Notion 子页 | `42547eb5-fd3c-816c-aec9-eccefcaffb91` |
| 本项目名册 DB（新库） | `42547eb5-fd3c-81f3-bc24-f9ec4d05da2c` |

落在 `data/notion_ids.json`（gitignored）。`database_id` 默认指新库；写旧库时临时切到 `source_db` 再还原
（范例：`scripts/add_video_people.sh`）。

## 环境前置（每个 shell 都要）
```bash
export SSL_CERT_FILE=/etc/ssl/cert.pem   # 本机 python 缺 CA，不加则 Notion API 全 SSL 失败
```

## 流水线（顺序不可调换）
```
merge_backfill.py → apply_p4_verdicts.py → apply_p5_realdates.py
                  → compute_ratings.py → build_dashboard.py
```
一条龙：`bash scripts/publish2.sh`（merge→判定→真日→星级→build→cp 根 index.html→红线扫描→commit/push）。
merge 从源文件重建 SSOT，不认识 `verified`/`rating`/`date_status`，会直接覆盖；手动重跑 merge 后三步必补跑。

## ★ batch_ssot_recovered.json（本项目特有）
上游 `batch_daily.json`（约 1457 条历史日增）被 gitignore、公网仓库从未跟踪。缺它时 merge 重建只有
608 条 → 被防回退门禁拦下。本项目从 SSOT 反推生成 `data/batch_ssot_recovered.json`
（104 人/2078 条快照）挂进 `_MERGE_APPEND`。**它是 merge 输入源之一，不可删、不可手改。**

## 字段语义
`quote` = 中文译文；**`quote_en` = 原话**。引用/核对页面一律读 `quote_en`。无 `quote_en` 的条目说明
`quote` 本来就是中文原话。「最新言论」按 `date`（发表日）分档，不是 `collected_on`（入库日）。

## 三道静默门禁（都 exit 0，看不出异常）
1. 人工判定写进 batch 源文件 = 白写。唯一落点 `data/p4_verdict_*.json`，schema 猜错会被**静默忽略**，
   写完必回查 SSOT 的 `verified`。
2. `FC_ALLOW_SHRINK` 防回退：人数/条数减少即 exit 2。原因与解法全在 **stderr**，禁用 `>/dev/null 2>&1`。
3. `_YR_RE` 不认 19xx/24xx，`target_year` 为空是常态（全库约 43 条）。

## 星级口径（Chao 2026-08-24 拍板）
Wilson 95% 置信下界排序 → 已评级群体内按百分位定星（前10%=5★…其余1★）。只判已到期预言；
`judged<3` 标 `rating_provisional`（前端「暂定」灰）；三档 hit/miss/unclear，模糊一律 unclear 不强判。

## 新增人物 / batch 文件纪律
1. 先查重 + 只在既有枚举里选 `person_type` / `domain`（九类：金融经济/地缘军事/自然灾害/科技AI未来/
   社会政治/健康疫情/灵性个人/科学意识/金融市场）。
2. 写 `data/batch_<name>.json`。
3. **两处都要加**（`merge_backfill.py`）：`_MERGE_APPEND` 元组 + 加载列表，且排在 `batch_daily.json` **之前**。
   漏了会被整体覆盖 = 删光该人历史预言。
4. 跑流水线 → `add_person_to_notion.py <id>` → `publish2.sh` → 验证。

## ⛔ 永久禁令
- **永不运行 `scripts/sync_notion_full.py`**（先清空全库再重写，2026-10-03 把 Notion 清到只剩 57 行）。
  对账红了只准 `add_person_to_notion.py <id…>` / `--update <id…>`。
- 绝不用被 `ANONYMIZED_` 污染的人名去搜索 → 停跑报告。
- 个人仓绝不进内网标识 / 密钥 / Notion 坐标。
- **不要用 delegate_task 做采集**：本机子 agent 约 60 秒被中断（`session turn lease lost`），
  白跑还连带杀父会话。采集由主 agent 自己 `web_search` + `web_extract`。
- `add_person_to_notion.py` 已加 flock 锁（`scripts/.notion_write.lock`）：并发灌库会撞出同名重复行
  （2026-11-28 实际撞出 10 条）。

## 发布
`scripts/publish2.sh`：**无 Cloudflare 段**（本机无 `CLOUDFLARE_API_TOKEN`）、无内网 monorepo/vibe 段。
公网入口暂无（旧 GitHub Pages 因账号风控 404）。验收看末行 `OK <时间> 人 <N> <M>` 与 `remote: <sha>`。

## cron（全部 deepseek-flash）
| ID | 时间 JST | 干什么 |
|---|---|---|
| `d52b5772ca65` | 13:20 每日 | 日增：轮转 20 位在世者抓 7 天内新预言 → `batch_daily.json` |
| `80a945351288` | 每 2h × 6 轮 | 11 月缺口回填 2026-11-01~11-28，每次 20 人 → `batch_nov_backfill.json` |
| `cc58f813f15c` | 02:05 每日 | 上下文归档追加 `docs/context-log.md`（local 静默） |

## 已知隐患
- 4 人 `alive=None`（Gilliland / Rense / Salla / Rosicrucian）。
- 根 `index.html` 11.3MB 单文件，每天提交会让仓库膨胀（上游知情接受）。
- `docs/context-log.md` 继承自上游（76KB），只追加不重写。
- 到期预言滚动判定尚未自动化。
