#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 27 轮（cron 5 人/轮）：2026-11 缺口回填，位置 81-85。
只合并追加 predictions，绝不覆盖历史；落盘后更新 .backfill_idx。
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BATCH = os.path.join(BASE, "data", "batch_nov_backfill.json")
IDX = os.path.join(BASE, "data", ".backfill_idx")
COL = "2026-12-04"

NEW = [
    # ---------------- Susan Miller ----------------
    {
        "id": "susan_miller",
        "p": [{
            "summary": "11月16日火星合木星是本月亮点：合相开启新周期、火星放大木星的馈赠，建议11月16日周一起动新项目，好处可延续数月",
            "detail": "出处为她在 astrologyzone 发布的 11 月月讯（2026-11-03）。她说本月挑战与机会并存：水星与金星仍在逆行，但两者都会在 11 月 13 日转顺，所以建议等到这天之后再开始假日购物；往年水星更晚才逆行、才会扰乱 12 月的购物与运输，今年不会出现这个问题。11 月 9 日天蝎 17 度新月带来的挑战她认为读者应付得来，11 月 24 日双子 2 度满月与不可测的天王星合相、并直接对冲太阳，更难处理，她在月运里给了应对办法。全月亮点是 11 月 16 日火星与「吉星」木星会合：合相开启新周期、火星会放大木星的礼物，带来大好机会与可能的利润，她强调选在 11 月 16 日周一启动某件事，并称能从中受益数月。",
            "date": "2026-11",
            "target_date": "2026-11-16",
            "domain": "灵性个人",
            "source_url": "https://www.astrologyzone.com/monthly-news-from-susan-miller-november-2026/",
            "quote": "本月亮点在 11 月 16 日到来，火星加入吉星木星，带来大好机会与可能的利润。选一件想在 11 月 16 日周一启动的事。",
            "quote_en": "The highlight of the month arrives on November 16 when Mars joins good-fortune Jupiter, creating great opportunity and possible profit... Choose something to launch on Monday, November 16!",
            "collected_on": COL,
        }],
    },
    # ---------------- Jiang Xueqin ----------------
    {
        "id": "jiang_xueqin",
        "p": [
            {
                "summary": "2027年前后美国将被迫重启全国征兵：伊朗地面战抽干兵源，18-26岁男性或被征召引发国内反弹；同期ICE权力远超想象、国民警卫队进所有大城市以备经济崩溃",
                "detail": "Marca 2026-11-29 根据他在 Jack Neel Podcast 与公开演讲整理出五个 2027 情景，这是其中两条。他判断单靠空袭无法在伊朗取得决定性结果，美军终将被拖进山地地面战：「我认为这场美伊战争只会升级……你会看到对伊朗的地面入侵，美国会被困在那里四年——我认为这还是乐观估计，可能是十年、二十年。」为支撑长期海外战事，他预测华盛顿将在 2027 年前重建全国征兵制，可能征召 18 至 26 岁男性，并引发广泛国内抵制；预见到反战示威与经济动荡，他判断联邦当局会重度依赖内部安全力量，称「ICE 的权力会远超人们想象。他们要把国民警卫队部署到美国所有大城市，因为他们在为经济崩溃做准备。」",
                "date": "2026-11",
                "target_date": "2027",
                "domain": "地缘军事",
                "source_url": "https://www.marca.com/en/lifestyle/world-news/2026/11/29/these-are-the-most-chilling-predictions-from-jiang-xueqin-the-chinese-nostradamus-war-recession-and-more-for-2027.html",
                "quote": "ICE 的权力会远超人们想象。他们要把国民警卫队部署到美国所有大城市，因为他们在为经济崩溃做准备。",
                "quote_en": "ICE will be much more powerful than people imagine. They want to deploy the National Guard to all major cities in America because they're preparing for economic collapse.",
                "collected_on": COL,
            },
            {
                "summary": "霍尔木兹海峡一旦持续受阻，将点燃全球通胀：全球约五分之一海运原油经此通行，油价、天然气、化肥价格齐涨，供应链断裂拖垮全球经济",
                "detail": "同篇（Marca，2026-11-29）他把「全球经济与供应链崩解」列为五个多米诺情景之一，而不是孤立冲击：因为全球约五分之一的海运原油要经过霍尔木兹海峡，战时一旦让这条水道持续受阻，油价、天然气与化肥的成本都会飙升，进而撕裂全球供应链，与地面战、征兵、国内镇压等环节在 2027 年连锁相撞。他自述依据是历史周期、博弈论与各方的战略动机，而非超自然预知；Marca 同时指出他早前对法国选举、特朗普副手人选等的预测曾经落空。",
                "date": "2026-11",
                "target_date": "2027",
                "domain": "金融经济",
                "source_url": "https://www.marca.com/en/lifestyle/world-news/2026/11/29/these-are-the-most-chilling-predictions-from-jiang-xueqin-the-chinese-nostradamus-war-recession-and-more-for-2027.html",
                "quote": "全球约五分之一的海运原油经霍尔木兹海峡通行，战事让这条水道持续受阻，油价、天然气与化肥成本就会飙升，供应链随之崩解。",
                "quote_en": "Because roughly one-fifth of the world's seaborne crude passes through the Strait of Hormuz, sustained wartime disruption in the waterway would send oil, natural gas, and fertilizer costs soaring, unraveling global supply chains.",
                "collected_on": COL,
            },
        ],
    },
    # ---------------- Kushal Kumar ----------------
    {
        "id": "kushal_kumar",
        "p": [
            {
                "summary": "11月15日复盘：他约14个月前预判的「2026年11月中美国航空业路障」应验，全国性超过四小时的FAA停飞后航空公司陷入大规模积压",
                "detail": "2026-11-15 在 Medium 发文，标题即《Mid-November 2026 roadblocks in the US aviation sector forecasted nearly 14 months ago》。文中把当年美国航空业遭遇的这轮停摆——联邦航空管理局(FAA)全国范围超过四小时的停飞，随后航空公司要消化的大规模积压——作为他提前约 14 个月写下的年度预测应验的证据。他长期以印度吠陀占星(mundane astrology)做跨国年度预测，这篇属于事后核对性质，不是新加预言。",
                "date": "2026-11",
                "target_date": "2026-11",
                "domain": "社会政治",
                "source_url": "https://medium.com/@kushal1948",
                "quote": "2026年11月中，美国航空业的路障——约14个月前就已预测。",
                "quote_en": "Mid-November 2026 roadblocks in the US aviation sector forecasted nearly 14 months ago.",
                "collected_on": COL,
            },
            {
                "summary": "11月24日发文：德国国会11月13日通过二战后最大规模情报改革，他称这是自己提前近15个月写下的预测落地",
                "detail": "2026-11-24 在 Medium 撰文《On 13 November 2026, the German parliament approved historic intelligence reforms since World War…》。他指出德国议会 11 月 13 日表决通过、拆除了战后数十年对情报机构的限制，称之为二战以来历史性的情报改革；并回溯这是他近 15 个月前为德国做的 2026 年度吠陀占星预测中已点出的走向。同一尾部他还发了 11 月 19 日一篇：欧洲反导系统 FREYJA 推进、丹麦居中枢位置，称该线索出自 2025 年 7 月 22 日为丹麦撰写的 2026 年预测。",
                "date": "2026-11",
                "target_date": "2026-11-13",
                "domain": "社会政治",
                "source_url": "https://medium.com/@kushal1948",
                "quote": "2026年11月13日，德国国会通过了二战以来的历史性情报改革。",
                "quote_en": "On 13 November 2026, the German parliament approved historic intelligence reforms since World War II.",
                "collected_on": COL,
            },
            {
                "summary": "11月21日：印度饼干与烘焙板块2026年尤其是11月出现一波大推进，他称出自其《India in year 2026》年度吠陀预测",
                "detail": "2026-11-21 在 Medium 发文《A major push in India's biscuit and bakery sector during 2026, particularly in November and…》。他称这条判断出自其年度预测文章《India in year 2026 — Vedic astrology predictive inputs》，即他认为印度饼干与烘焙行业在 2026 年内、尤其是 11 月前后会出现一轮明显推进。属于事后核对帖，把已发生的行业动向与旧预测对齐。",
                "date": "2026-11",
                "target_date": "2026-11",
                "domain": "金融经济",
                "source_url": "https://medium.com/@kushal1948",
                "quote": "印度饼干与烘焙板块在2026年、尤其是11月出现一波大推进。",
                "quote_en": "A major push in India's biscuit and bakery sector during 2026, particularly in November.",
                "collected_on": COL,
            },
            {
                "summary": "11月19日：欧洲反弹道导弹防御系统FREYJA正落地、丹麦在其中居核心角色，他称2025年7月为丹麦做2026预测时已指出",
                "detail": "2026-11-19 在 Medium 发文《Europe's anti-ballistic missile defence system FREYJA is on the way: Denmark also plays its central…》。他认为欧洲反导体系 FREYJA 正在推进成军，丹麦不只是参与方而是关键一环；并称该线索早在近 16 个月前（2025 年 7 月 22 日）为丹麦撰写的 2026 年度吠陀占星预测里就已给出。",
                "date": "2026-11",
                "target_date": "2026",
                "domain": "地缘军事",
                "source_url": "https://medium.com/@kushal1948",
                "quote": "欧洲反导系统FREYJA正在路上，丹麦同样扮演其核心角色。",
                "quote_en": "Europe's anti-ballistic missile defence system FREYJA is on the way: Denmark also plays its central role.",
                "collected_on": COL,
            },
        ],
    },
    # ---------------- Jimena La Torre ----------------
    {
        "id": "jimena_la_torre_argentina",
        "p": [
            {
                "summary": "11月定调「放下与转化」：11月12日水星转顺解冻对话与谈判，金星停在天秤护住感情与团队协作，11月22日太阳入射手，全月为2027周期打地基",
                "detail": "Revista GENTE 2026-11-02 刊出她对 11 月十二星座的整体框架：太阳与水星先过天蝎座，11 月 22 日太阳转入射手；水星自 11 月 12 日起恢复顺行，此前卡住的对话、谈判与项目重新流动；金星持续停在天秤座，为感情和谐与团队合作提供支撑。她按旬(decanato)拆解并锚定月相节点，推荐紫色作为本月「更新振动」的颜色，把 11 月 3 日祖先纪念日与 11 月 13 日周五定为清理与「解放」仪式，主旨是放下旧包袱、重排关系，为 2027 周期播种。",
                "date": "2026-11",
                "target_date": "2026-11",
                "domain": "灵性个人",
                "source_url": "https://www.revistagente.com/horoscopo/las-12-predicciones-de-jimena-la-torre-para-los-signos-del-zodiaco-en-noviembre-el-mes-para-soltar-y-transformar",
                "quote": "11月是「放下与转化」之月：11月12日水星转顺，卡住的对话、谈判与项目重新流动。",
                "quote_en": "",
                "collected_on": COL,
            },
            {
                "summary": "白羊11月分旬：第一旬受土星海王逆行拖累、靠家人撑住学业搬迁，20-21日月亮过白羊回血；第二旬为全月星象最受益、家中可能添丁；第三旬正面应对金星对冲",
                "detail": "同一篇（2026-11-02）按旬给出的白羊细节：第一旬(1-10日)因土星与海王星逆行会遇到压力与延误，适合到近水处旅行疏压，家人支持能帮她/他完成学业、落实搬家、恢复元气，11 月 20-21 日月亮进入白羊可更新活力；第二旬被列为全月星象最受益者，前提是加强家庭联结、迎接可能的诞生，别被工作与金钱的过度思虑牵走；第三旬须正面处理金星对冲，以耐心与韧性守住 8 月以来启动的计划，借权威人物或伴侣之力推进。她给白羊的辅助色是绿色（补天秤能量）。",
                "date": "2026-11",
                "target_date": "2026-11",
                "domain": "灵性个人",
                "source_url": "https://www.revistagente.com/horoscopo/las-12-predicciones-de-jimena-la-torre-para-los-signos-del-zodiaco-en-noviembre-el-mes-para-soltar-y-transformar",
                "quote": "白羊第二旬是全月星象最受益者，但被提醒要加强家庭联结、迎接可能的诞生。",
                "quote_en": "",
                "collected_on": COL,
            },
        ],
    },
]

SKIP = ["stephan_schwartz"]


def main():
    with open(BATCH, encoding="utf-8") as f:
        data = json.load(f)

    by_id = {x["id"]: x for x in data}
    added = 0
    for item in NEW:
        pid = item["id"]
        if pid not in by_id:
            raise SystemExit("id 不在 batch 文件中: %s" % pid)
        ent = by_id[pid]
        existing = {p.get("summary", "").strip() for p in ent.setdefault("predictions", [])}
        for p in item["p"]:
            if p["summary"].strip() in existing:
                continue
            ent["predictions"].append(p)
            existing.add(p["summary"].strip())
            added += 1

    with open(BATCH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    with open(IDX, "w") as f:
        f.write("85")

    print("added=%d  people_touched=%d  skipped=%s" % (added, len(NEW), ",".join(SKIP)))
    print("total predictions in batch file:", sum(len(x.get("predictions", [])) for x in data))


if __name__ == "__main__":
    main()
