import json, os

TODAY = '2026-12-06'

new = [
    {
        'id': 'michele_knight',
        'display_name': 'Michele Knight',
        'predictions': [
            {
                'summary': '12月7日当周星象预报：天王星与冥王星精准三合重塑命运，水星入射手带来灵感、9日射手座新月开启新年愿望窗口',
                'detail': '12月7日当周（12月7-13日）周运，她把天王星与冥王星的精准三合定为本周主轴，称"一年前的你已像远亲"，信念、野心与旅行冲动同时被撬动；12月6日水星入射手座，7日水星三合白羊座海王星，利创意、浪漫与灵性启示；8日水星对冲双子座天王星，易有突发消息或计划被改；9日射手座新月（她写作New Micromoon）三合狮子座木星，宜许下"生日月愿望"，同日金星刑冥王星带来欲望与执念的考验；10日土星顺行、12日海王星顺行，长期卡住的目标开始推进；13日木星在狮子座停滞转逆，过去的好运线索值得回看。她另给出12月全月节点：21日太阳入摩羯、24日巨蟹座满月超级月亮（情绪浓、易把旧故事翻上来）、26日水星刑海王星、31日太阳与水星三合火星，跨年时行动力最强。',
                'date': '2026-12',
                'target_date': '2026-12-07',
                'domain': '灵性个人',
                'source_url': 'https://horoscope.co.uk/sagittarius/',
                'quote_en': 'The exact Uranus-Pluto trine is working through the hidden areas of your chart, encouraging you to understand the past from a completely different perspective.',
                'collected_on': TODAY,
            }
        ],
    },
    {
        'id': 'bopolny',
        'display_name': 'Bo Polny',
        'predictions': [
            {
                'summary': '12月初把《启示录》18章"巴比伦倾覆"直接扣在美元上，用光明节 1-2-4-8 序列定出12月为预言观察窗口，称全球主义者财富体系将在12月崩塌',
                'detail': '12月初在 X 上发布「DECEMBER: Globalists WEEP & SCREAM as Their Money CRASHES | Rev. 18 WEALTH TRANSFER PROPHECY」，与 Pastor Manny 一起把《启示录》18章"巴比伦大城倾覆"直接映射到美元：他认为无锚货币体系就是当代巴比伦，崩塌当天财富将被"转移"到教会。时间刻度用的是光明节（Hanukkah）的 1-2-4-8 递增数列，叠加此前反复使用的儒略历/以诺历换算，据此把整个12月标为"观察窗口"，而不给具体单日。他此前在11月27日 His Glory 访谈中也说过市场只走完第一腿下跌、第二腿"才是史诗级的"，并把白银的目标价从 600 美元一路说到 1000 美元/盎司。依据是经文日期推演加图表，没有给出崩盘点位。',
                'date': '2026-12',
                'target_date': '2026-12',
                'domain': '金融市场',
                'source_url': 'https://ghostarchive.org/archive/bSWA5',
                'quote_en': 'DECEMBER: Globalists WEEP & SCREAM as Their MONEY CRASHES | Rev. 18 WEALTH TRANSFER PROPHECY',
                'collected_on': TODAY,
            },
            {
                'summary': '12月3日发布视频，断言白宫将陷入"大混乱"、银行网点/ATM/信用卡体系"全部黑掉"，把宏观崩盘具体化为支付清算层面的系统性中断',
                'detail': '12月3日发布视频《PANDEMONIUM in the WHITE HOUSE — Banks, ATMs & Credit Cards GO DARK. EVERYTHING!》，标题即其核心断言：白宫会出现"大混乱"，银行、ATM 与信用卡支付将"全部黑掉"，即一场落到普通人日常支付层面的系统性中断。这是他11月以来"收割季→死亡天使→巴比伦倾覆→财富转移"时间线的落地版本：此前他把11月下旬到12月初定为关键节点，并预判会出现一次"黑色星期一"式暴跌，随后才是"红海奇迹"式反转。该页为镜像页，仅见标题与发布日期，未展开具体时点与触发机制。',
                'date': '2026-12',
                'target_date': '2026-12',
                'domain': '金融市场',
                'source_url': 'https://rumble.com/v7jbt1m-pandemonium-in-the-white-house-banks-atms-and-credit-cards-go-dark.-everyth.html',
                'quote_en': 'PANDEMONIUM in the WHITE HOUSE — Banks, ATMs & Credit Cards GO DARK. EVERYTHING!',
                'collected_on': TODAY,
            },
        ],
    },
]

path = 'data/batch_daily.json'
old = []
if os.path.exists(path):
    old = json.load(open(path))

by_id = {p['id']: p for p in old}
added = 0
for person in new:
    tgt = by_id.get(person['id'])
    if tgt is None:
        old.append(person)
        by_id[person['id']] = person
        added += len(person['predictions'])
        continue
    exist = {p.get('summary') for p in tgt.get('predictions', [])}
    for p in person['predictions']:
        if p['summary'] in exist:
            continue
        tgt.setdefault('predictions', []).append(p)
        exist.add(p['summary'])
        added += 1

json.dump(old, open(path, 'w'), ensure_ascii=False, indent=1)
print('people_in_file', len(old), 'added', added,
      'total_preds', sum(len(x.get('predictions', [])) for x in old))

# advance rotation
N = len(json.load(open('data/daily_targets.json')))
cur = int(open('data/.rotation_idx').read().strip() or 0) if os.path.exists('data/.rotation_idx') else 0
nxt = (cur + 10) % N
open('data/.rotation_idx', 'w').write(str(nxt))
print('rotation', cur, '->', nxt, 'N', N)
