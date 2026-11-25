#!/usr/bin/env python3
"""金枪口吻体检（注：基准来自 whisper 转写，其标点偏稀，真稿子句显得偏长；手写稿标点密，平均 5–7 字属正常。最该盯的是 ≥15 字长句和禁词）
：python3 voice_check.py 稿子.txt   （或 echo "稿子" | python3 voice_check.py -）
对照 253 条金枪原声转写的统计值，标出偏离和 AI 味词。"""
import re, sys

BASE = {"avg": 8.0, "short": 36, "long": 5, "ni": 20.0, "wo": 10.0, "women": 1.0, "jiushi": 6.0}
BANNED = ["在这个时代", "这个时代下", "我们要学会", "我们要", "真正的", "意义", "赋能", "底层逻辑", "认知升级",
          "与自己和解", "每个人都值得", "愿你", "其实我想说", "首先", "其次", "总而言之", "综上", "希望对你",
          "你觉得呢", "欢迎在评论区", "评论区告诉我", "说白了", "我们总觉得", "大家好", "今天聊聊", "或许",
          "某种程度上", "值得一提", "不可否认", "毋庸置疑", "换句话说", "与此同时", "因此", "然而", "此外"]
TAILS = ["你看", "是吧", "懂吗", "你想想", "说实话", "记住了", "很简单", "就这么简单", "为啥", "人家", "好家伙", "嘛", "呗"]

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "-"
    t = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    t = re.sub(r"[【\[].*?[】\]]", "某", t)
    body = re.sub(r"\s+", "", t)
    n = max(len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", body)), 1)  # 只数字，不数标点
    cl = [c for c in re.split(r"[，。,.?？!！；;：:…—\-“”\"「」]", body) if c]
    L = [len(c) for c in cl] or [0]
    avg = sum(L) / len(L)
    short = sum(1 for x in L if x <= 6) / len(L) * 100
    long_ = sum(1 for x in L if x >= 15) / len(L) * 100
    k = 1000 / n
    women = body.count("我们")
    ni = body.count("你") * k
    wo = (body.count("我") - women) * k
    jiushi = body.count("就是") * k
    print(f"字数 {n}（Jasper 语速约 {n/4:.0f} 秒；金枪语速约 {n/5:.0f} 秒）  子句 {len(L)} 个")
    def row(name, val, base, good):
        flag = "✅" if good else "⚠️"
        print(f"{flag} {name}: {val:.1f}   （金枪 {base}）")
    row("平均子句字数（宜 5–10）", avg, BASE["avg"], 5 <= avg <= 10)
    row("≤6字短句占比%（宜 25–75）", short, BASE["short"], 25 <= short <= 75)
    row("≥15字长句占比%", long_, BASE["long"], long_ <= 10)
    row("「你」每千字", ni, BASE["ni"], ni >= 12)
    row("「我们」每千字", women * k, BASE["women"], women * k <= 4)
    row("「就是」每千字", jiushi, BASE["jiushi"], jiushi >= 2)
    hits = [w for w in BANNED if w in body]
    print(("⚠️ AI 味词：" + "、".join(hits)) if hits else "✅ 没有禁词")
    tails = [w for w in TAILS if w in body]
    print(f"{'✅' if 2 <= len(tails) <= 5 else '⚠️'} 口头小尾巴 {len(tails)} 种：{'、'.join(tails) or '无'}（建议 2–5 种；为啥/很简单/人家都算）")
    longs = [c for c in cl if len(c) >= 15]
    if longs:
        print("⚠️ 建议拆开的长句：")
        for c in longs[:8]:
            print("   ·", c)

if __name__ == "__main__":
    main()
