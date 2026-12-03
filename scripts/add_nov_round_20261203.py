import json, os

PATH = 'data/batch_nov_backfill.json'

NEW = [
  {
    "id": "tyler_henry",
    "predictions": [
      {
        "summary": "11月22日发读心片段：解读时一只猫的讯息传来，由此展开关于意识、沟通以及「我们用符号在两边寻找意义」的论述",
        "detail": "2026年11月22日，Tyler Henry 在其 Instagram 账号 @tylerhenrymedium 发布一段读心片段，称日前在解读时「一只猫传来讯息」，并把这件事引申为一个关于意识、沟通与象征符号的话题——他说这让人看到我们在两个世界之间寻找意义时所依赖的符号机制。帖子没有点名该猫对应的逝者身份，也没有给出具体人物、地点或可核对的事件与时间，属于通灵解读中的象征性辨识片段。其手法延续「以逝者生前生活细节（此处为宠物）建立辨识度，再让委托人确认」的取证式通灵路径，用以支撑「意识可跨死亡延续」的核心主张。因为不含任何公开可验证的预测目标，本条只能作为其通灵方法论的样本收录，不进入应验判定。",
        "date": "2026-11-22",
        "target_date": "",
        "domain": "灵性个人",
        "source_url": "https://www.instagram.com/tylerhenrymedium/",
        "quote_en": "A cat came through during a reading the other day and what unfolded was a fascinating insight into the implications of consciousness, communication, and the symbols we use to find meaning in both.",
        "collected_on": "2026-12-03",
        "date_status": "verified"
      },
      {
        "summary": "感恩节前发帖：纪念逝去亲人的方式没有唯一标准，有人延续旧传统、有人另创新方式、也有人需要暂时离开节日聚会，并称解读显示「他们理解我们选择记住他们的方式」",
        "detail": "2026年11月24日，Tyler Henry 在感恩节前发文，围绕节日期间如何面对逝去的亲人展开。他写道：纪念所爱与所失之人的方式没有唯一解——有人会延续旧传统，有人会创造新的方式，也有人需要暂时完全离开节日庆祝；并称一段解读恰好优美地提醒了这件事：逝去的亲人理解我们选择记住他们的方式。这条内容仍是通灵框架下的安抚性表述，而非对未来的预测，没有涉及任何具体人物、事件、数字或时间点，也不构成可检验的预言。它可以说明其内容策略：在大众情绪节点（感恩节、追思季）用共情话语维持受众黏性，并为付费虚拟集体解读导流——同月19日的帖子即在宣传当晚的会员制线上集体解读。",
        "date": "2026-11-24",
        "target_date": "",
        "domain": "灵性个人",
        "source_url": "https://www.instagram.com/tylerhenrymedium/",
        "quote_en": "As we head into this Thanksgiving week, remember there's no one way to honor the people we love and miss. Some of us will celebrate old traditions, some will create new ones, and some may need to step away from the festivities altogether. As this reading so beautifully reminds us, our loved ones understand the ways we choose to remember them.",
        "collected_on": "2026-12-03",
        "date_status": "verified"
      }
    ]
  }
]

data = json.load(open(PATH))
idx = {p['id']: p for p in data}
added = 0
for person in NEW:
    tgt = idx.get(person['id'])
    if tgt is None:
        data.append(person)
        added += len(person['predictions'])
        continue
    have = {q.get('summary', '').strip() for q in tgt.get('predictions', [])}
    for q in person['predictions']:
        if q['summary'].strip() not in have:
            tgt['predictions'].append(q)
            added += 1

json.dump(data, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('added', added, 'total_persons', len(data), 'total_preds', sum(len(p.get('predictions', [])) for p in data))

open('data/.backfill_idx', 'w').write('38')
print('idx -> 38')
