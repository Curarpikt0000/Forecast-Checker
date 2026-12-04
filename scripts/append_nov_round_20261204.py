# -*- coding: utf-8 -*-
"""2026-12-04 轮：11月回填 第 71-75 位（michele_knight / ezmoney / kushal_kumar / xiaoxiayijing / rosicrucian_order_amorc）
只做增量追加，绝不覆盖已有 predictions。
"""
import json, os, sys, time

BATCH = 'data/batch_nov_backfill.json'
IDX = 'data/.backfill_idx'

NEW = [
    {
        "id": "michele_knight",
        "display_name": "Michele Knight",
        "predictions": [
            {
                "summary": "11月24日双子座满月超级月亮合天王星，突发的会面或消息将改变既定计划；11月28日金星六合木星叠加火象大三角，是她称为全年最好的感情与享乐日之一；11月29日天王星三合冥王星带来改变方向的命运转折",
                "detail": "在2026年11月20日发布的周运《23rd November 2026 Weekly Astrology Forecast For All Signs》中，她按12星座逐一给出判断：太阳进入射手座并三合白羊座的海王星，让人重新相信自己的梦想，会冒出非常规的想法把人带向目标；11月24日双子座满月（超级月亮）合天王星，突发的会面或一条信息可能改变原有计划，她提醒「最好的想法可能来自最不可能的地方」；火星进入处女座，要求把灵感落成具体任务，把健康与小事的账算清楚会带来大回报；11月28日金星六分木星、加上月亮组成大火象三角，是她称为「全年最好的关系、爱情、玩乐与愉悦日之一」；11月29日天王星三合冥王星带来「命运的意外转折」，帮助人换方向。总体定调为乐观回归、冒险能量恢复。",
                "date": "2026-11",
                "target_date": "2026-11",
                "domain": "灵性个人",
                "source_url": "https://micheleknight.com/articles/astrology/23rd-november-2026-weekly-astrology/",
                "quote_en": "The 28th is one of the best days of the year for relationships, love, fun and pleasure, thanks to Venus sextile Jupiter. ... Uranus trine Pluto on the 29th brings the possibility of an unexpected twist of fate that helps you change direction.",
                "collected_on": "2026-12-04"
            },
            {
                "summary": "11月29日当周：天王星与冥王星形成精准三合，可重塑金钱与事业的获取方式；12月4日金星回到亲密宫并带出财务议题，火星刑天王星引发的工作变数最终会转向对自己有利",
                "detail": "据其2026年11月28日发布的周运《29th November 2026 Weekly Astrology Forecast For All Signs》，她强调本周天王星与冥王星的精准三合是主线：金牛座部分写「天王星在丰盛宫与事业宫的冥王星相连，你可以改变自己获取所需的方式」，并提示要正视自己已经改变、旧有技能或角色可能已经outgrown；太阳三合土星则要求处理一桩搁置已久的财务或情感事务，掌控之后会如释重负。白羊座部分给出更具体的时间点：12月4日金星回到亲密宫，同时水星刑木星，「恼人的财务议题需要关注」，会让人过于慷慨；火星刑天王星带来工作上的复杂情况或意外消息，第一反应想硬碰，但她判断「局势应当会转向对你有利」；周末水星在射手座三合白羊座海王星，直觉与灵性好奇被唤醒。",
                "date": "2026-11",
                "target_date": "2026-12",
                "domain": "灵性个人",
                "source_url": "https://micheleknight.com/articles/astrology/29th-november-2026-weekly-astrology/",
                "quote_en": "Venus returns to your intimacy zone on the 4th ... Pesky financial matters also demand attention, especially with Mercury square Jupiter tempting you to be your usual extravagantly generous self. Mars square Uranus is a different beast altogether. A work complication or unexpected message initially pokes your buttons ... but hold your hooves as the situation should turn in your favour.",
                "collected_on": "2026-12-04"
            }
        ]
    },
    {
        "id": "kushal_kumar",
        "display_name": "Kushal Kumar",
        "predictions": [
            {
                "summary": "重申日本的外科与脑科学重大研究突破将落在2026年11月16日至12月31日窗口，并称推力集中在12月最后10到12天",
                "detail": "2026年11月26日他在Medium发文《Japan's neurological and surgical breakthroughs begin to unfold on 16 November and after in 2026》，引用自己2025年8月4日《Vedic astrology predictive insights for Japan during year 2026》第9段的原文，把窗口锁定为2026年11月16日至12月31日，并特别指出「最后10到12天（12月中下旬）会有额外推力」。文中列举了窗口开启后的日本进展：11月16日日本厚生劳动省对NIPRO与札幌医科大学的STEMIRAC干细胞产品给出正式上市批准（日本首个从条件性批准转为正式批准的再生医疗产品，用于脊髓损伤导致的神经症状）；同日大阪大学衍生企业宣布准备启动植入式无线脑机接口（BCI）临床试验；AMED与欧盟委员会续签跨境医疗对策研究合作；11月18日盐野义完成收购Intra Bio以扩充罕见神经疾病管线；11月19日富士通与国立癌症研究中心东医院验证AI临床试验匹配系统。他并称12月16日至31日东京、京都、大阪有神经工程与神经外科国际会议，与他预测的高峰窗口几乎重合。",
                "date": "2026-11",
                "target_date": "2026-12",
                "domain": "健康疫情",
                "source_url": "https://medium.com/@kushal1948/japans-neurological-and-surgical-breakthroughs-begin-to-unfold-on-16-november-and-after-in-2026-85c177de39e3",
                "quote_en": "During 16 November to 31 December in 2026, Japan may be found actively and strongly engaged in .........Some significant research achievement in surgery, brain, and the like appears to be becoming a reality. These indications may have particular push during the last 10 to 12 days of December 2026.",
                "collected_on": "2026-12-04"
            },
            {
                "summary": "重申德国战略与军事雄心在2026年11月中至12月底走强，高峰在12月最后两周，但过程会撞上财务或商业竞争类阻碍",
                "detail": "2026年11月24日他在Medium发文《On 13 November 2026, the German parliament approved historic intelligence reforms since World War II》，以德国联邦议院11月13日以308票对190票、71票弃权通过二战后最重大情报改革（允许情报机构从情报收集转向进攻性行动，多数条款2026年12月31日生效）来印证自己2025年8月31日年度预测的第9段。该段原文预测：2026年11月中至12月底是德国战略与军事类雄心获得力量与支持的时段，可能出现「以无人机或高技术现代化竞争性武器取得空中优势」的机会，太空与航空业受到鼓舞，农业与农产品向好，有分量的盟友支持随手可得；并特别强调高峰在「12月最后两周」，且这些机会「不会没有阻碍或限制性的路障，可能来自财务或商业竞争对手」。他把12月31日多数条款生效对应到「12月最后两周」这一时点。",
                "date": "2026-11",
                "target_date": "2026-12",
                "domain": "地缘军事",
                "source_url": "https://medium.com/@kushal1948/on-13-november-2026-the-german-parliament-approved-historic-intelligence-reforms-since-world-war-2916247f113a",
                "quote_en": "This is a time when strategic and military related ambitions get strength and support. Opportunities of air dominance through drones or high-tech modern competitive military weapons may become available for tapping. ... This scenario may come up during Mid-November to December end, particularly during last fortnight of December in 2026. But be clarified that the said enthusing opportunities and support may not be without encountering obstructive or restrictive roadblocks, which may be financial or from business competitors.",
                "collected_on": "2026-12-04"
            }
        ]
    }
]

# 本轮跳过（无 2026-11 公开预言内容 / 搜索未命中）
SKIPS = [
    {"id": "ezmoney", "display_name": "易經交易攻守道", "reason": "web_search 未命中其 2026-11 台股/台指期发言，命中结果均为财经媒体与分析师，非本人内容"},
    {"id": "xiaoxiayijing", "display_name": "小夏易經視角", "reason": "web_search 未命中其 2026-11 公开发言"},
    {"id": "rosicrucian_order_amorc", "display_name": "Rosicrucian Order AMORC", "reason": "仅命中活动公告（含取消场次），无预言性内容"},
]


def norm(s):
    return (s or '').strip().replace(' ', '').replace('\u3000', '')


def main():
    batch = json.load(open(BATCH, encoding='utf-8'))
    by_id = {p['id']: p for p in batch}
    added = 0
    for rec in NEW:
        if rec['id'] not in by_id:
            batch.append(rec)
            by_id[rec['id']] = rec
            added += len(rec['predictions'])
            continue
        tgt = by_id[rec['id']]
        seen = {norm(p.get('summary')) for p in tgt.get('predictions', [])}
        seen_urls = {(p.get('source_url'), norm((p.get('quote_en') or '')[:40])) for p in tgt.get('predictions', [])}
        for p in rec['predictions']:
            key = norm(p['summary'])
            ukey = (p.get('source_url'), norm((p.get('quote_en') or '')[:40]))
            if key in seen or ukey in seen_urls:
                print('DUP skip:', rec['id'], p['summary'][:30])
                continue
            tgt.setdefault('predictions', []).append(p)
            seen.add(key)
            seen_urls.add(ukey)
            added += 1
        if not tgt.get('display_name'):
            tgt['display_name'] = rec['display_name']

    json.dump(batch, open(BATCH, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(IDX, 'w') as f:
        f.write('75')
    print('people in batch:', len(batch))
    print('new predictions added:', added)


if __name__ == '__main__':
    main()
