#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""篇目总表（吕氏春秋）：十二纪六十篇为口径主表，八览六十三、六论三十六、序意一另附计数。

产出：book/卷表.md、book/chapters.json（补齐待写条目）、docs/mulu.html。
用法：python3 scripts/build_mulu.py [--write]
"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK, DOCS = os.path.join(ROOT, "book"), os.path.join(ROOT, "docs")
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()

JI = [
    ("孟春纪", ["孟春纪", "本生", "重己", "贵公", "去私"]),
    ("仲春纪", ["仲春纪", "贵生", "情欲", "当染", "功名"]),
    ("季春纪", ["季春纪", "尽数", "先己", "论人", "圜道"]),
    ("孟夏纪", ["孟夏纪", "劝学", "尊师", "诬徒", "用众"]),
    ("仲夏纪", ["仲夏纪", "大乐", "侈乐", "适音", "古乐"]),
    ("季夏纪", ["季夏纪", "音律", "音初", "制乐", "明理"]),
    ("孟秋纪", ["孟秋纪", "荡兵", "振乱", "禁塞", "怀宠"]),
    ("仲秋纪", ["仲秋纪", "论威", "简选", "决胜", "爱士"]),
    ("季秋纪", ["季秋纪", "顺民", "知士", "审己", "精通"]),
    ("孟冬纪", ["孟冬纪", "节丧", "安死", "异宝", "异用"]),
    ("仲冬纪", ["仲冬纪", "至忠", "忠廉", "当务", "长见"]),
    ("季冬纪", ["季冬纪", "士节", "介立", "诚廉", "不侵"]),
]

PLAN = {"论人": "LS035", "圜道": "LS036", "孟夏纪": "LS037", "诬徒": "LS038", "用众": "LS039",
        "仲夏纪": "LS040", "大乐": "LS041", "制乐": "LS048", "明理": "LS049",
        "孟秋纪": "LS050", "振乱": "LS051", "禁塞": "LS052", "怀宠": "LS053",
        "仲秋纪": "LS054", "决胜": "LS055", "爱士": "LS056", "异用": "LS064",
        "仲冬纪": "LS065", "至忠": "LS066", "当务": "LS067", "季冬纪": "LS068",
        "介立": "LS069", "诚廉": "LS070", "不侵": "LS071"}

TI = {"孟春纪": "月令", "仲春纪": "月令", "季春纪": "月令", "孟夏纪": "月令", "仲夏纪": "月令",
      "季夏纪": "月令", "孟秋纪": "月令", "仲秋纪": "月令", "季秋纪": "月令", "孟冬纪": "月令",
      "仲冬纪": "月令", "季冬纪": "月令"}


def existing():
    m = {}
    for p in sorted(glob.glob(os.path.join(BOOK, "LS*.md"))):
        b = os.path.basename(p)[:-3]
        cid, rest = b.split("-", 1)
        name = rest.split("·", 1)[1] if "·" in rest else rest
        m.setdefault(name, []).append(cid)
    return m


def main():
    have = existing()
    rows = []
    for ji, names in JI:
        for k, name in enumerate(names, 1):
            cid = ""
            if name in have:
                cid = sorted(have[name])[0]
            elif name in PLAN:
                cid = PLAN[name]
            state = "已成" if (cid and cid in have.get(name, [])) else "待写"
            rows.append(dict(ji=ji, name=name, seq=k, cid=cid,
                             ti=TI.get(name, "杂篇"), state=state))
    n_done = sum(1 for r in rows if r['state'] == '已成')
    n_todo = len(rows) - n_done
    print("十二纪 %d 篇：已成 %d、待写 %d" % (len(rows), n_done, n_todo))
    if "--write" not in sys.argv:
        for r in rows:
            if r['state'] == '待写':
                print("  待写", r['cid'], r['ji'], r['name'])
        return 0

    # 1 卷表.md
    L = ["# 篇目表", "",
         "口径：底本汉籍 KR3j0009《呂氏春秋》（四部丛刊本，含高诱注）十二纪。"
         "十二纪每纪五篇（纪首一＋四篇），凡六十篇，此为主表。",
         "八览六十三篇、六论三十六篇、叙意一篇，本轮未起，另计于表末，不混入十二纪之数。", "",
         "| 编号 | 纪 | 纪内序 | 篇 | 体 | 状态 |", "|---|---|---|---|---|---|"]
    for r in rows:
        L.append("| %s | %s | %d | %s | %s | %s |" %
                 (r['cid'] or "—", r['ji'], r['seq'], r['name'], r['ti'], r['state']))
    L += ["", "十二纪合计：%d 篇＝已成 %d＋待写 %d。" % (len(rows), n_done, n_todo),
          "", "别计（本轮未起）：八览六十三篇、六论三十六篇、叙意一篇，共一百篇；本书全数一百六十篇。", ""]
    open(os.path.join(BOOK, "卷表.md"), "w", encoding="utf-8").write("\n".join(L))

    # 2 chapters.json：本书全目＝十二纪 60＋已有览论 11，保留他字段
    old = json.load(open(os.path.join(BOOK, "chapters.json"), encoding="utf-8"))
    oldmap = {c['id']: c for c in old['chapters']}
    jilist = [r['ji'] for r in rows]
    chs = []
    for r in rows:
        if not r['cid']:
            continue
        c = oldmap.get(r['cid'], {})
        c.update({"id": r['cid'], "公": r['ji'], "公序": jilist.index(r['ji']) + 1,
                  "篇": r['name'], "篇序": r['seq'], "章": 1,
                  "章题": "%s·%s" % (r['ji'], r['name']),
                  "page": "ch/%s.html" % r['cid'].lower(), "体": r['ti'], "state": r['state']})
        chs.append(c)
    used = {c['id'] for c in chs}
    for c in old['chapters']:          # 十二纪之外的旧页（览、论、叙意）原样保留
        if c['id'] not in used:
            chs.append(c)
    json.dump({"book": "吕氏春秋", "count": len(chs), "chapters": chs},
              open(os.path.join(BOOK, "chapters.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("chapters.json：%d 条（十二纪 %d ＋ 旧页余 %d）" %
          (len(chs), len(rows), len(chs) - len(rows)))

    # 3 docs/mulu.html
    css = open(os.path.join(ROOT, "scripts/_style.css"), encoding="utf-8").read()
    tr = []
    for r in rows:
        cls = {"已成": "", "待写": ' class="todo"'}.get(r['state'], "")
        link = ('<a href="ch/%s.html">%s</a>' % (r['cid'].lower(), r['name'])
                if r['state'] == '已成' else r['name'])
        tr.append('<tr%s><td>%s</td><td>%s</td><td>%d</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                  % (cls, r['cid'] or "—", r['ji'], r['seq'], link, r['ti'], r['state']))
    html = ('<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>篇目总表｜润泽说 道可道之吕氏春秋</title><style>%s</style></head><body>'
            '<div class="wrap"><h1 class="ch">篇目总表</h1>'
            '<p>口径：底本 KR3j0009《呂氏春秋》十二纪，每纪五篇，凡六十篇。'
            '八览六十三、六论三十六、叙意一，本轮未起，未入此表。</p>'
            '<p class="meta">十二纪 %d 篇　·　已成 %d　·　待写 %d　·　v%s</p>'
            '<table><tr><th>编号</th><th>纪</th><th>纪内序</th><th>篇</th><th>体</th><th>状态</th></tr>%s</table>'
            '<p><a href="index.html">← 目录</a>　<a href="book.html">卷首</a></p>'
            '</div><style>.todo td{color:#8a8378}table{border-collapse:collapse;width:100%%;font-size:14px}'
            'td,th{padding:6px 10px 6px 0;border-bottom:1px solid #E7E0D4;text-align:left}</style>'
            '</body></html>' % (css, len(rows), n_done, n_todo, VER, "".join(tr)))
    open(os.path.join(DOCS, "mulu.html"), "w", encoding="utf-8").write(html)
    print("已写 book/卷表.md、book/chapters.json、docs/mulu.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
