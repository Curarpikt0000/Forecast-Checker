import json, os, sys

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
PATH = os.path.join(D, "batch_nov_backfill.json")
COLLECTED = "2026-12-05"

NEW = [
    {
        "id": "matt_fraser",
        "display_name": "Matt Fraser",
        "predictions": [
            {
                "summary": "断言亡者会借节日的食物与厨房细节传讯，逝者要的不是让家人「熬过」节日，而是让他们「真正过」节日",
                "detail": "他在2026-11-18官网博文里讲了几年前与妻子Alexa参加圣诞派对的一幕：刚进屋，一位母亲之灵就开始对他说话，展示她家的圣诞厨房——炉子上咕嘟着一锅焦糖巧克力、台面上摊着麦片、什锦果仁与椒盐卷饼，满屋甜香。灵把他带到女儿Gemmy面前，Gemmy几周前刚在十月的一场车祸里同时失去父母。Matt把看到的厨房与那锅糖片说出来时Gemmy落泪：她自六岁起每年站小凳子上与母亲一起搅锅做这款糖片。母亲的要求是今年继续为兄弟姐妹做下去，并补一句「别忘放开心果」。他由此断言逝者要的不是家人熬过节，而是真正过节，并称已故亲人希望生者容许自己笑、团聚与庆祝。",
                "date": "2026-11",
                "target_date": "",
                "domain": "灵性个人",
                "source_url": "https://meetmattfraser.com/a-christmas-message-from-the-other-side/",
                "quote": "她不想让Gemmy只是熬过这个节日，她想让她真正过这个节日。",
                "quote_en": "She didn't want Gemmy to survive the holidays. She wanted her to live them.",
                "collected_on": COLLECTED,
            }
        ],
    },
    {
        "id": "abhigya_anand",
        "display_name": "Abhigya Anand",
        "predictions": [
            {
                "summary": "2026年11月警告未来三到四年内可能出现一次重大对抗，但愿它不升级为世界大战；并称数据与算法已成为新世界秩序的权力基础",
                "detail": "2026-11-20播客《THE NEXT WORLD ORDER: ASTROLOGY, HISTORY AND THE FUTURE》（Tomorrow, Today，与Shekhar Natarajan对谈，全长约2小时17分）中，他先把当前资源集中的程度与历史上不平等急剧扩大的时期相比，警告未来三到四年内可能出现一次重大对抗，同时明确表示希望它不要演变成世界大战（该表述出自节目页结构化摘要的54:02–55:11段，非逐字原话）。他同意线上网络会跨国界造出新的族群认同，并把高度不安全与资源集中连成社会撕裂的成因；谈《摩诃婆罗多》时说它讲的是权力、达摩，以及「无法再被改革的制度或领袖终将被移除」。他也承认占星常被指为伪科学，占星师对制造恐慌与浅薄论断负有责任。",
                "date": "2026-11",
                "target_date": "",
                "domain": "地缘军事",
                "source_url": "https://pod.wave.co/podcast/tomorrow-today/the-next-world-order-astrology-history-and-the-future-abhigya-anand-x-shekhar-natarajan",
                "quote": "三到四年内可能出现一次重大对抗——希望它不会变成世界大战",
                "quote_en": "",
                "collected_on": COLLECTED,
            }
        ],
    },
    {
        "id": "nigel_gaisie_ghana",
        "display_name": "Nigel Gaisie 尼日尔·盖西",
        "predictions": [
            {
                "summary": "2026年11月称看到未来三十年基督教的标准持续下滑：年轻一代牧者只求速成与金钱，不愿付祷告与受苦的代价",
                "detail": "在2026-11-11上线的Adom TV访谈中，盖西说他「为未来三十年的基督教哭泣」——他看到基督教的标准在下滑，年轻牧者想走捷径，想一夜之间达到他多年熬出来的位置，却不愿走那段过程。他以自己为例：从晚上11点祷告到凌晨1点，「如果我不来，他们就不祷告，这是重活」。他称这些年轻人满脑子世俗之事，只想要钱，叫他们去传福音又做不好；部分人还受那些过度强调预言恩赐的牧者影响，把事奉做成表演。他呼吁年轻牧者向其他神仆学习、耐住熬炼。这是他11月唯一一条面向未来的公开判断，其余11月发言（回应批评、劝先知Roja少涉政治）均为评论而非预言。",
                "date": "2026-11",
                "target_date": "",
                "domain": "灵性个人",
                "source_url": "https://www.ghanaweb.com/GhanaHomePage/entertainment/I-cry-for-Christianity-in-the-next-30-years-Nigel-Gaisie-bemoans-2060835",
                "quote": "很可怕，因为我为未来三十年的基督教哭泣。他们没有热忱与激情，却想一夜之间达到我达到的位置。",
                "quote_en": "It is terrible because I cry for Christianity for the next 30 years. They don't have the zeal and passion. They want to achieve what I have achieved overnight.",
                "collected_on": COLLECTED,
            }
        ],
    },
]

batch = json.load(open(PATH, encoding="utf-8"))
index = {p["id"]: p for p in batch}
added = 0
for rec in NEW:
    if rec["id"] in index:
        tgt = index[rec["id"]]
        seen = {p.get("summary", "") for p in tgt.get("predictions", [])}
        for p in rec["predictions"]:
            if p["summary"] not in seen:
                tgt.setdefault("predictions", []).append(p)
                seen.add(p["summary"])
                added += 1
    else:
        batch.append(rec)
        index[rec["id"]] = rec
        added += len(rec["predictions"])

json.dump(batch, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(D, ".backfill_idx"), "w").write("47")
print("ADDED", added, "PEOPLE", len(batch), "TOTAL_PREDS", sum(len(p.get("predictions", [])) for p in batch))
