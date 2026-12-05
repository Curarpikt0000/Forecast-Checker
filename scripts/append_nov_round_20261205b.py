#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-11 缺口回填 第 17/18/20/21/23 位（小批次 cron 轮次）。
只写 batch_nov_backfill.json 源文件（在 merge 的 _MERGE_APPEND 白名单内，安全追加）。
"""
import json
import os
import subprocess

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PATH = os.path.join(ROOT, "data", "batch_nov_backfill.json")
COLLECTED = subprocess.run(["date", "+%F"], capture_output=True, text=True,
                           env={**os.environ, "TZ": "Asia/Tokyo"}).stdout.strip()

NEW = [
    {
        "id": "julia_mossbridge",
        "display_name": "Julia Mossbridge",
        "predictions": [
            {
                "summary": "办公室壁橱里一台室温运行的光子「时间机器」已给出早期实时预测结果，但她承认技术仍属初步、未达可验证标准",
                "detail": "在《Why Files》三小时半的 The Basement 访谈中，她把自己三十年研究压缩成一句话：光携带关于接下来要发生什么的信息。她说自己办公室壁橱里放着一台室温运行的光子实验装置，基于「未来信息可回传到光子」的假设，装置在实时预测随机结果上已出现早期正结果，但她当场承认这项技术仍属初步、离可重复验证还远。她同时把预知拆成三类：事件发生前约半秒的无意识生理反应（presentiment）、秒到分钟级的无意识行为预知（Daryl Bem 那类反应时实验）、以及有意识的远程观看；认为三者的差别只在「意识参与程度」与「提前多长时间」这两个维度上。（2026-11-16《The Why Files: Operation Podcast》The Basement 访谈）",
                "date": "2026-11",
                "target_date": "",
                "domain": "科学意识",
                "source_url": "https://pod.wave.co/podcast/the-why-files-operation-podcast-2/the-basement-julia-mossbridge-time-loops-cosmic-consciousness-and-psychic-children",
                "quote": "光携带关于接下来要发生什么的信息",
                "quote_en": "",
                "collected_on": COLLECTED,
            },
            {
                "summary": "公开以亲身证词指认童年被抽去做「秘密天赋测试」：喝了粉色饮料后对后续毫无记忆",
                "detail": "她与主持人 AJ Gentile 在节目中互相确认：两人小时候都被从课堂叫走参加一个「天赋项目」，各自都喝下一杯粉色饮料，之后对发生的事情毫无记忆。她把这段经历当作「秘密儿童测试」的亲身证词，并据此延伸出两条主张：一，非说话（nonspeaking）自闭症者具备超出常理的感知与表达能力，社会应给予伦理与心理保护；二，爱本身能提升直觉通道，且这种状态可以被实验测量。她在同一场访谈中承认，这些解读多数「仍属不确定、有争议」。（2026-11-16 同场访谈，另见 2026-11-12 Joe Rogan Experience #2496 谈同一批主题）",
                "date": "2026-11",
                "target_date": "",
                "domain": "灵性个人",
                "source_url": "https://podcastrex.com/shows/the-why-files-operation-podcast/the-basement-julia-mossbridge-time-loops-cosmic-consciousness-and-psychic-children/transcript",
                "quote": "我们小时候都被叫去参加一个天赋项目，还喝了粉色饮料，之后什么都不记得",
                "quote_en": "",
                "collected_on": COLLECTED,
            },
        ],
    },
    {
        "id": "ray_kurzweil",
        "display_name": "Ray Kurzweil",
        "predictions": [
            {
                "summary": "2032年前后达到「长寿逃逸速度」，2035年前后生物学模拟将取代大部分人体药物试验",
                "detail": "在 NextMed Health 与 Daniel Kraft 的炉边对谈里（视频 2026-11-06 发布），他开场即断言 AI 最重大的改变不在聊天机器人在健康与医疗，并列举已经发生的进展：老药新用、AlphaFold 预测蛋白结构、Moderna 用它设计疫苗、AI 设计的药物已进临床试验、基因编辑猪肾移植、手术机器人。他给出两个新时间点：2035 年前后，人体药物试验的大部分生物学环节可由模拟替代；2032 年前后达到「长寿逃逸速度」，即每过一年科学延长的预期寿命超过一年。算力侧他给的数字是 1939 年至今同价位算力增长约 75 京倍，并重申 2029 年达到 AGI、2045 年把智能扩展一百万倍。",
                "date": "2026-11",
                "target_date": "2032",
                "domain": "科技AI未来",
                "source_url": "https://pinfuatlas.ai/voices/ray-kurzweil-nextmed-health-2026-11/",
                "quote": "2032年前后达到长寿逃逸速度，2035年前后生物学模拟可替代人体药物试验",
                "quote_en": "",
                "collected_on": COLLECTED,
            },
            {
                "summary": "把长寿逃逸速度的口径从2032提前到2029年，限定条件是「真正跟上技术的人」",
                "detail": "在 StarTalk（Neil deGrasse Tyson 主持，2026-11-09 发布）访谈里，他谈长寿逃逸速度时说：只要人真正跟上技术，「我认为我们到 2029 年就能做到」——比他此前公开的 2032 年说法再提前三年。他同时复盘了 AI 专家共识的移动轨迹：1999 年斯坦福为他的预言专门开会，多数人说要 100 年；一年前变成 2042；三个月前变成 2030，正一路向他靠拢。他重申 2029 年通过图灵测试即等同 AGI，并说届时机器要通过图灵测试反倒得先「把自己变笨」，否则能力一露就被认出是机器；2030 年代新皮层无需手术即可连到云端。",
                "date": "2026-11",
                "target_date": "2029",
                "domain": "科技AI未来",
                "source_url": "https://exa.ai/library/podcast/9z4wttyrh44/episode/vtsddkd6q73",
                "quote": "只要真正跟上技术，我认为我们到2029年就能做到",
                "quote_en": "And if you're actually in touch with the technology, I believe we'll get there by 2029.",
                "collected_on": COLLECTED,
            },
        ],
    },
]


def key(p):
    return (p.get("summary", "").strip(), p.get("source_url", "").strip())


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    idx = {p["id"]: p for p in data}
    added = 0
    for person in NEW:
        tgt = idx.get(person["id"])
        if tgt is None:
            tgt = {"id": person["id"], "display_name": person["display_name"], "predictions": []}
            data.append(tgt)
            idx[person["id"]] = tgt
        seen = {key(p) for p in tgt["predictions"]}
        for pred in person["predictions"]:
            if key(pred) in seen:
                continue
            tgt["predictions"].append(pred)
            seen.add(key(pred))
            added += 1
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("added", added,
          "| people", len(data),
          "| preds", sum(len(p["predictions"]) for p in data),
          "| collected_on", COLLECTED)


if __name__ == "__main__":
    main()
