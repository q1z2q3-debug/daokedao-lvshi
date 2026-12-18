#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建《润泽说 道可道之吕氏春秋》卷首页与站首页。

源：book/*.md（前言、序、体例、篇目表）；篇文件 book/CJ###-*.md（有则并入目录）
产出：docs/book.html（封面·扉页·前言·序·体例·篇目表）、docs/index.html（目录入口）
用法：python3 scripts/build_book.py
"""
from datetime import date
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import daokedao_book as kit  # noqa: E402

SITE = "https://q1z2q3-debug.github.io/daokedao-lvshi"
REPO = "https://github.com/q1z2q3-debug/daokedao-lvshi"
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
def _build_date():
    try:
        return subprocess.check_output(['git', 'log', '-1', '--format=%cd', '--date=short'],
                                       text=True).strip() or date.today().isoformat()
    except Exception:
        return date.today().isoformat()


DATE = _build_date()


def _apk_info():
    cands = sorted(glob.glob(os.path.join(ROOT, "dist", "daokedao-lvshi-*.apk")),
                   key=lambda p: [int(x) for x in os.path.basename(p).split("-v")[1].split(".apk")[0].split(".")])
    if not cands:
        return "daokedao-lvshi.apk", "—", "—"
    p = cands[-1]
    mb = os.path.getsize(p) / 1048576.0
    import hashlib
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return os.path.basename(p), ("%.1f MB" % mb), sha[:8]


APK_NAME, APK_SIZE, APK_SHA = _apk_info()
if APK_SIZE == "—":
    APKBLOCK = "<!-- apk-dl:start -->\n<!-- apk-dl:end -->"
else:
    APKBLOCK = ('<!-- apk-dl:start -->\n<div class="apk-dl"><p><a class="apk-btn" href="dl/'
                + APK_NAME + '">下载安卓安装包（APK）↓　' + APK_SIZE + '</a></p>\n'
                '<p class="note">零权限、断网可读，含全书全文与双图；校验值见 '
                '<a href="dl/SHA256SUMS.txt">SHA256SUMS</a>（SHA-256 ' + APK_SHA + '…）。</p></div>\n'
                '<!-- apk-dl:end -->')
CSS = open(os.path.join(ROOT, "scripts/_style.css"), encoding="utf-8").read()
CSS += "\n.wrap table.t{width:100%;table-layout:fixed}\n.wrap table.t td,.wrap table.t th{word-break:break-word}\n"
book = os.path.join(ROOT, "book")
docs = os.path.join(ROOT, "docs")


def md2html(path):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--no-highlight", path],
                          capture_output=True, text=True, check=True).stdout


COVER = kit.cover(
    title="吕氏春秋",
    sub="十二纪 · 八览 · 六论读本",
    tag="一 百 六 十 篇 · 分 篇 读 本",
    seal="呂",
    gatha_first=("流水不腐", "户枢不蠹"),
    gatha_second=("天下非一人之天下", "天下人之天下也"),
    meta=["底本　汉籍 KR3j0009《呂氏春秋》（四部丛刊本，含高诱注）",
          "参校　陈奇猷《吕氏春秋校释》、许维遹《吕氏春秋集释》",
          "体例　十二纪 · 一篇一课 · 六层十节 · 双图双版", "v" + VER + " · 二〇二六"],
)

FRONTIS = kit.frontis(
    title="润泽说 道可道之吕氏春秋",
    sub="十二纪 · 八览 · 六论读本",
    lines=[
        ("底本", "《呂氏春秋》，依四部丛刊本（汉籍 KR3j0009，含高诱注），经文与注分列，异文入校勘"),
        ("参校", "陈奇猷《吕氏春秋校释》、许维遹《吕氏春秋集释》；《礼记·月令》《淮南子》《史记》互见之文（异文不改原文）"),
        ("体例", "一篇一课、一篇一号（LS 编号）；每课六层十节：解题、原文、注、疏、分寸、今日读法、与今日何干、校勘、存疑、断语；图一「事象图」待图位，图二「义理图」由 scripts/gen_ls_fig.py 程序出图"),
        ("篇次", "本书一百六十篇：十二纪六十（每纪五篇，纪首一＋四篇）、八览六十三、六论三十六；另《序意》一篇。本轮先收十二纪六十，八览六论留后续批次，篇目表内逐篇标「已成／待写」"),
        ("图", "图一待图位（本轮不生图，页内留 story 占位与 .ph 待图说明）；图二义理图纸墨五色，一图一义、断语压底"),
        ("版本", "v%s · 二〇二六" % VER),
    ],
)

SECTIONS = [("前言", "前言-读吕氏春秋之前.md"), ("序", "序-为什么读吕氏春秋.md"),
            ("体例", "体例.md"), ("篇目表", "卷表.md"),
            ("卷末小结 · 卷一 十二纪·春", "卷末小结-卷一.md"),
            ("卷末小结 · 卷二 十二纪·夏", "卷末小结-卷二.md"),
            ("卷末小结 · 卷三 十二纪·秋", "卷末小结-卷三.md"),
            ("卷末小结 · 卷四 十二纪·冬", "卷末小结-卷四.md"),
            ("卷末小结 · 卷五 八览六论（并全书终）", "卷末小结-卷五.md")]

body = []
for name, fn in SECTIONS:
    p = os.path.join(book, fn)
    if os.path.exists(p):
        body.append('<section class="ch" id="%s">%s</section>' % (name, md2html(p)))

TPL = open(os.path.join(ROOT, "scripts/_shell_book.html"), encoding="utf-8").read()
SHELL = (TPL.replace("__COVER__", COVER).replace("__FRONTIS__", FRONTIS)
            .replace("__BODY__", "\n".join(body))
            .replace("__VER__", VER).replace("__DATE__", DATE)
            .replace("__APKBLOCK__", APKBLOCK))
os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, "book.html"), "w", encoding="utf-8").write(SHELL)

d = json.load(open(os.path.join(book, "chapters.json"), encoding="utf-8"))
done = sum(1 for c in d["chapters"] if glob.glob(os.path.join(book, c["id"] + "-*.md")))
total = len(d["chapters"])

groups = []
for c in d["chapters"]:
    if not glob.glob(os.path.join(book, c["id"] + "-*.md")):
        continue
    if not groups or groups[-1][0] != c["公"]:
        groups.append((c["公"], []))
    groups[-1][1].append(c)
grp_html = "".join(
    '<h3>%s</h3><ul class="list">%s</ul>' % (
        g, "".join('<li><a href="%s">%s　%s</a></li>'
                   % (c["page"], c["id"], c["章题"]) for c in cs))
    for g, cs in groups) or '<ul class="list"><li class="todo">正文尚未开笔。</li></ul>'

INDEX = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>润泽说 道可道之吕氏春秋</title>
<style>%s</style>
</head>
<body>
<div class="bar"><div></div><div><span class="bname">润 泽 说 · 道 可 道 之 吕 氏 春 秋</span></div></div>
<div class="wrap">
<h1 class="ch">润泽说 道可道之吕氏春秋</h1>
<p>《吕氏春秋》一百六十篇：十二纪六十（每纪五篇，纪首一＋四篇）、八览六十三、六论三十六，另《序意》一篇。底本四部丛刊本（汉籍 KR3j0009，含高诱注），经文与注分列。此本一篇一课、一篇一号，每课六层十节（解题、原文、注、疏、分寸、今日读法、与今日何干、校勘、存疑、断语）；图一待图位、图二出义理图。本轮先收十二纪六十，八览六论留后续批次，篇目表内逐篇标「已成／待写」。</p>
<p><a href="mulu.html">▸ 篇目总表（应有篇数 · 已成 · 待写 · 亡阙，进度可查）</a>　<a href="book.html">▸ 进入卷首（封面 · 扉页 · 前言 · 序 · 体例 · 篇目表）</a></p>
<p class="t">已成 %d 章 / 共 %d 章　·　v%s</p>
__APKBLOCK__

<h2>已成章目</h2>
%s
<div class="foot"><div>润泽说 道可道之吕氏春秋　v%s　（%s）</div>
<div><a href="mulu.html">篇目表</a><a href="book.html">卷首</a><a href="%s">GitHub</a></div></div>
</div>
</body>
</html>
""" % (CSS, done, total, VER, grp_html, VER, DATE, REPO)

INDEX = (INDEX.replace("__APKBLOCK__", APKBLOCK)
         .replace("__APKSHA__", APK_SHA))
open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(INDEX)
open(os.path.join(docs, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
print("book.html / index.html 已出，已成 %d/%d 章" % (done, total))
