# -*- coding: utf-8 -*-
"""故事图 v2 生成器：导读四格 + 分幕（场景/对白/后果/史源）+ 一线 + 余波 + 读法。
用法：python3 scripts/build_story_ls.py            # 生成 DATA 里全部
      python3 scripts/build_story_ls.py ls012a     # 只生成一张
"""
import os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """html,body{margin:0;padding:0;background:#F7F4EE;color:#3A322A;
 font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;-webkit-font-smoothing:antialiased}
.page{max-width:880px;margin:0 auto;padding:42px 40px 52px;box-sizing:border-box}
.head{border-bottom:1px solid #DCD5C8;padding-bottom:16px}
.kicker{font-size:11.5px;letter-spacing:.26em;color:#9A4B2A}
h1{font-size:27px;margin:10px 0 6px;letter-spacing:.06em;font-weight:600}
.sub{font-size:13px;color:#7C6D5C;letter-spacing:.04em;line-height:1.7}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#E4DCCD;border:1px solid #E4DCCD;margin:20px 0 26px}
.meta div{background:#FBF8F1;padding:11px 13px}
.meta b{display:block;font-size:10.5px;letter-spacing:.2em;color:#9A4B2A;font-weight:500;margin-bottom:5px}
.meta span{font-size:12.5px;color:#3A322A;line-height:1.6}
.act{position:relative;border:1px solid #E2D9C8;background:#FBF8F1;padding:20px 22px 18px;margin:0 0 18px}
.act:before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:#C9BFAC}
.act-hd{display:flex;align-items:baseline;gap:12px;border-bottom:1px dashed #E2D9C8;padding-bottom:10px;margin-bottom:12px}
.no{font-size:11px;letter-spacing:.16em;color:#9A4B2A;border:1px solid #D9B39C;padding:2px 7px;white-space:nowrap}
.act-hd h2{font-size:15.5px;margin:0;letter-spacing:.04em;font-weight:600;flex:1}
.when{font-size:11.5px;color:#8A7E6D;letter-spacing:.04em;white-space:nowrap}
.scene p{font-size:15px;line-height:1.98;margin:0 0 9px;text-align:justify;text-justify:inter-ideograph}
.dlg{margin:12px 0 4px;padding:0 0 0 14px;border-left:2px solid #C9BFAC}
.dlg .who{display:block;font-size:11.5px;letter-spacing:.1em;color:#9A4B2A;margin-bottom:3px}
.dlg .say{font-size:14.5px;line-height:1.85;color:#41382F;display:block}
.act.has-dlg .dlg{border-left-color:#D9B39C}
.step{margin:12px 0 4px;border:1px solid #E4DCCD;background:#F7F2E8}
.step div{padding:9px 13px;border-bottom:1px solid #EDE6DA;font-size:13.5px;line-height:1.8;color:#4A4038}
.step div:last-child{border-bottom:none}
.step em{font-style:normal;color:#9A4B2A;margin-right:10px;letter-spacing:.08em}
.effect{margin:14px 0 0;padding:9px 13px;background:#F2ECE0;font-size:13px;line-height:1.8;color:#5A4C3D}
.effect b{color:#9A4B2A;font-weight:600;letter-spacing:.08em;margin-right:8px}
.src{margin:11px 0 0;font-size:12px;line-height:1.8;color:#8A7E6D}
.src b{color:#6B6155;font-weight:600;letter-spacing:.08em;margin-right:8px}
.tl{margin:30px 0 26px;padding:0 6px}
.tl-h{font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:14px}
.tl-track{position:relative;display:flex;justify-content:space-between;padding-top:14px}
.tl-track:before{content:"";position:absolute;left:4%;right:4%;top:5px;height:1px;background:#DCD5C8}
.tl-item{position:relative;flex:1;text-align:center;padding:0 4px}
.tl-item:before{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:7px;height:7px;border-radius:50%;background:#9A4B2A}
.tl-item em{display:block;font-style:normal;font-size:11px;color:#9A4B2A;letter-spacing:.06em;margin-bottom:4px}
.tl-item span{font-size:12px;line-height:1.65;color:#5A4C3D}
.after{border-top:1px solid #DCD5C8;border-bottom:1px solid #DCD5C8;padding:16px 0;margin:0 0 22px}
.after b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:8px;font-weight:600}
.after p{font-size:14.5px;line-height:1.95;margin:0;text-align:justify}
.howto{background:#FBF8F1;border:1px solid #E2D9C8;padding:16px 20px}
.howto b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:9px;font-weight:600}
.howto ol{margin:0;padding-left:18px}
.howto li{font-size:13.5px;line-height:1.9;color:#4A4038;margin-bottom:5px}
.foot{margin-top:24px;font-size:11.5px;color:#8A7E6D;letter-spacing:.06em;line-height:1.8}
@media (max-width:640px){.page{padding:26px 20px 36px}.meta{grid-template-columns:repeat(2,1fr)}h1{font-size:22px}.tl-track{flex-direction:column;gap:18px;padding-top:0}.tl-track:before{display:none}.tl-item:before{display:none}.tl-item{text-align:left}}"""

DOC = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>图一 · 故事图 · %(title)s</title>
<style>
%(css)s
</style>
</head>
<body>
<div class="page">
  <div class="head">
    <div class="kicker">图一 · %(kind)s　GUANZI</div>
    <h1>%(title)s</h1>
    <div class="sub">%(sub)s</div>
  </div>
%(meta)s
%(acts)s
%(tl)s
<div class="after"><b>余波</b><p>%(after)s</p></div>
<div class="howto"><b>读法</b><ol>%(howto)s</ol></div>
  <div class="foot">%(foot)s</div>
</div>
</body>
</html>
"""


def story(cid, title, sub, meta, acts, tl, after, howto, foot, kind="故事图", tlhead="一线 · 本年前后"):
    m = "".join('<div><b>%s</b><span>%s</span></div>' % (k, v) for k, v in meta)
    a_html = []
    for i, a in enumerate(acts, 1):
        cls = "act has-dlg" if a.get("dlg") else "act"
        parts = ['<div class="%s">' % cls,
                 '  <div class="act-hd"><span class="no">%02d</span><h2>%s</h2><span class="when">%s</span></div>'
                 % (i, a["h"], a.get("when", ""))]
        parts.append('  <div class="scene">')
        for p in a.get("ps", []):
            parts.append("    <p>%s</p>" % p)
        if a.get("steps"):
            parts.append('    <div class="step">')
            for k, v in a["steps"]:
                parts.append('      <div><em>%s</em>%s</div>' % (k, v))
            parts.append('    </div>')
        for who, say in a.get("dlg", []):
            parts.append('    <div class="dlg"><span class="who">%s</span><span class="say">「%s」</span></div>' % (who, say))
        parts.append("  </div>")
        if a.get("effect"):
            parts.append('  <div class="effect"><b>后果</b>%s</div>' % a["effect"])
        if a.get("src"):
            parts.append('  <div class="src"><b>史源</b>%s</div>' % a["src"])
        parts.append("</div>")
        a_html.append("\n".join(parts))

    t = "".join('<div class="tl-item"><em>%s</em><span>%s</span></div>' % (k, v) for k, v in tl)
    tl_html = ('<div class="tl"><div class="tl-h">%s</div><div class="tl-track">%s</div></div>' % (tlhead, t)) if tl else ""
    h = "".join("<li>%s</li>" % x for x in howto)

    doc = DOC % dict(kind=kind, title=title, css=CSS, sub=sub, meta='<div class="meta">%s</div>' % m,
                     acts="\n".join(a_html), tl=tl_html, after=after, howto=h, foot=foot)
    open(os.path.join(ROOT, "assets/story/%s.html" % cid), "w", encoding="utf-8").write(doc)
    return len(doc)


DATA = {}


DATA["ls001a"] = dict(
    title="天人生成与三患",
    sub="LS001　卷一 十二纪·春｜经文见《吕氏春秋·孟春纪·本生》；全书开篇总纲之一",
    kind="论式图",
    meta=[("时", "秦统一前夜"), ("地", "秦·吕不韦门下"), ("体", "五段·养生论"), ("眼", "天人生成·勿撄·物养性·三患")],
    acts=[
        dict(h="一　天人生成之分", when="开篇", ps=[
            "始生之者，天也；养成之者，人也。",
            "能养天之所生而勿撄之谓天子。",
        ], dlg=[("经文", "立官者，以全生也。")],
           effect="一句话把「天子」从权位改成职责：不是统治天下，是不扰天生。",
           src="《吕氏春秋·本生》第一节"),
        dict(h="二　多官害生", when="第二节", ps=[
            "天子之动也，以全天为故者也；此官之所自立也。",
            "今世之惑主，多官而反以害生，则失所为立之矣。",
        ], dlg=[("经文", "譬之若修兵者，以备寇也；今修兵而反以自攻。")],
           effect="制度一旦背离设立的理由，就成了负担——这是全书第一记重锤。",
           src="《吕氏春秋·本生》第二节"),
        dict(h="三　轻重倒置", when="第三节", ps=[
            "夫水之性清，土者抇之，故不得清；人之性寿，物者抇之，故不得寿。",
            "物也者，所以养性也，非所以性养也。",
        ], dlg=[("经文", "不知轻重，则重者为轻，轻者为重矣。")],
           effect="手段变成目的，则所有判断反转；每动必败。",
           src="《吕氏春秋·本生》第三节"),
        dict(h="四　取舍有则", when="第四节", ps=[
            "声使聋必弗听，色使盲必弗视，味使瘖必弗食。",
            "利於性则取之，害於性则舍之。",
        ], dlg=[("经文", "此全性之道也。")],
           effect="不是禁欲，是「辨欲」：利的取，害的舍。",
           src="《吕氏春秋·本生》第四节"),
        dict(h="五　天全之效", when="第五节", ps=[
            "天全，则神和矣，目明矣，耳聪矣，三百六十节皆通利矣。",
            "上为天子而不骄，下为匹夫而不惛。",
        ], dlg=[("经文", "此之谓全德之人。")],
           effect="高位低位同一副面孔，不是修养，是「天全」之后自然的样子。",
           src="《吕氏春秋·本生》第五节"),
        dict(h="六　三患之判", when="末节", ps=[
            "出则以车，入则以辇，命之曰「招蹶之机」。",
            "肥肉厚酒，命之曰「烂肠之食」；靡曼皓齿、郑卫之音，命之曰「伐性之斧」。",
        ], dlg=[("经文", "三患者，贵富之所致也。")],
           effect="命名即判决：名字一立，态度就定了。",
           src="《吕氏春秋·本生》末节"),
    ],
    tl=[("一", "生成"), ("二", "多官"), ("三", "轻重"), ("四", "取舍"), ("五", "天全"), ("六", "三患")],
    tlhead="一线 · 从「天子」讲到「车辇酒色」，从最高的道理落到最俗的三件事",
    after="天给生、人养成；不扰才配称天子；设官为全生，官多反害生；物养性而非性养物，倒置则每动必败；声色滋味利则取害则舍；天全则神和目明；末以三患作判。六段一路收窄，收在最俗处。",
    howto=["「勿撄」可当一条做事原则：手别伸得太长；顺性者养，逆性者撄。",
           "「多官害生」可当一张流程体检表：每加一道手续，问它还在服务最初那个理由吗？",
           "「物养性而非性养物」可当一句自问：我是在用物养命，还是在用命换物？",
           "「利於性则取，害於性则舍」可当一条取舍法：不必禁欲，只须辨欲。",
           "三患三个名字可当三面镜子：逸、酒、色，各自都有一把「斧」。",
           "「上为天子而不骄，下为匹夫而不惛」——检验修养的，不是高位，是低位。",],
    foot="本书按：本篇为十二纪「春主生」的纲领篇；「役物」之喻与《荀子·修身》同语，可见战国末共识。　润泽说 道可道之吕氏春秋 · LS001",
)

DATA["ls002a"] = dict(
    title="遗弓三递与论相",
    sub="LS002　卷一 十二纪·春｜经文见《吕氏春秋·孟春纪·贵公》",
    kind="论式图",
    meta=[("时", "秦统一前夜"), ("地", "秦·吕不韦门下"), ("体", "七段·公论"), ("眼", "公则平·天下之天下·利而勿利·遗弓三递")],
    acts=[
        dict(h="一　公则平", when="开篇", ps=[
            "昔先圣王之治天下也，必先公。公则天下平矣。",
            "得天下之众矣，其得之以公，其失之必以偏。",
        ], dlg=[("经文", "平得於公。")],
           effect="一部兴亡史，压成十六个字：得之以公，失之以偏。",
           src="《吕氏春秋·贵公》第一节"),
        dict(h="二　天下之天下", when="第二节", ps=[
            "天下，非一人之天下也，天下之天下也。",
            "阴阳之和，不长一类；甘露时雨，不私一物。",
        ], dlg=[("经文", "万民之主，不阿一人。")],
           effect="天、地、人三级同证：不独厚、不私润、不偏阿。",
           src="《吕氏春秋·贵公》第二节"),
        dict(h="三　利而勿利", when="第三节", ps=[
            "伯禽将行，请所以治鲁。",
            "周公曰：利而勿利也。",
        ], dlg=[("经文", "利而勿利也。")],
           effect="治鲁第一句，不是如何收税，是「利民而不利己」。",
           src="《吕氏春秋·贵公》第三节"),
        dict(h="四　遗弓三递", when="第四节", ps=[
            "荆人遗弓而不肯索：荆人遗之，荆人得之，又何索焉？",
            "孔子曰：去其「荆」而可矣；老聃曰：去其「人」而可矣。",
        ], steps=[("荆人", "分国"), ("去荆", "不分国"), ("去人", "不分人")],
           effect="边界一层层撤掉，直到「至公」——极限，不是日常。",
           src="《吕氏春秋·贵公》第四节"),
        dict(h="五　天地之德", when="第五节", ps=[
            "天地大矣，生而弗子，成而弗有。",
            "万物皆被其泽，得其利，而莫知其所由始。",
        ], dlg=[("经文", "此三皇五帝之德也。")],
           effect="生而不以为子，成而不以为有——「不私」的最高形态。",
           src="《吕氏春秋·贵公》第五节"),
        dict(h="六　管仲论相", when="第六节", ps=[
            "公曰：鲍叔牙。管仲曰：不可——一闻人之过，终身不忘。",
            "隰朋：上忘而下畔，愧不若黄帝，而哀不己若者。",
        ], dlg=[("经文", "以贤下人，未有不得人者也。")],
           effect="记仇的人不能当国相：用人标准里，「容人」重于「洁廉」。",
           src="《吕氏春秋·贵公》第六节"),
        dict(h="七　四不与落点", when="末节", ps=[
            "大匠不斫，大庖不豆，大勇不斗，大兵不寇。",
            "桓公用管子而为五伯长；用竖刀而虫出於户。",
        ], dlg=[("经文", "智而用私，不若愚而用公。")],
           effect="最坏的聪明，不如最好的愚笨——下限之比，不是上限之比。",
           src="《吕氏春秋·贵公》末节"),
    ],
    tl=[("一", "公则平"), ("二", "天下"), ("三", "勿利"), ("四", "遗弓"), ("五", "天地"), ("六", "论相"), ("七", "落点")],
    tlhead="一线 · 公的层层加码，也是边界的层层撤除",
    after="先立「公则平」，再举天证（阴阳甘露）与人证（周公、荆人、老聃、管仲），末以「智而用私，不若愚而用公」一句判词收束。七段之中，「天下非一人之天下」最重，「利而勿利」最简，「一闻人之过终身不忘」最实。",
    howto=["「公则平」可当一条组织判断：不公之处，先不平，后不稳。",
           "「天下之天下」可当一句自问：我手里这件公器，我当私产了吗？",
           "「利而勿利」五字可当一条做事准则：对人有利，而自己不从中取私。",
           "遗弓三递可当一次边界反思：我这件事，卡在「国」上，还是「人」上？",
           "「一闻人之过，终身不忘」可当一条用人否决项：记仇者不可居大位。",
           "「大匠不斫」可当一条管理者戒律：位置越高，越不该亲自抡斧。",],
    foot="本书按：本篇为《吕氏春秋》「公天下」论纲领；「天下之天下」与《孟子》「天子不能以天下与人」互为表里。　润泽说 道可道之吕氏春秋 · LS002",
)

DATA["ls003a"] = dict(
    title="两举与杀子",
    sub="LS003　卷一 十二纪·春｜经文见《吕氏春秋·孟春纪·去私》",
    kind="论式图",
    meta=[("时", "秦统一前夜"), ("地", "秦·吕不韦门下"), ("体", "五段·去私论"), ("眼", "四无私·六禁重·两举·杀子·庖人")],
    acts=[
        dict(h="一　四无私", when="开篇", ps=[
            "天无私覆也，地无私载也，日月无私烛也，四时无私行也。",
            "行其德而万物得遂长焉。",
        ], dlg=[("经文", "行其德而万物得遂长焉。")],
           effect="天地无私，不是道德表演，是「让万物长」的条件。",
           src="《吕氏春秋·去私》第一节"),
        dict(h="二　六禁重", when="第二节", ps=[
            "声禁重，色禁重，衣禁重，香禁重，味禁重，室禁重。",
            "尧有子十人，不与其子而授舜；舜有子九人，不与其子而授禹。",
        ], dlg=[("经文", "至公也。")],
           effect="禁的是「过」，不是「有」；私在日常的样子，就是「过分」。",
           src="《吕氏春秋·去私》第二至三节"),
        dict(h="三　外举不避雠", when="第四节", ps=[
            "南阳无令，谁可为之？祁黄羊曰：解狐可。",
            "平公曰：解狐非子之雠邪？对曰：君问可，非问臣之雠也。",
        ], dlg=[("经文", "国人称善焉。")],
           effect="五秒钟换一把尺子——不是大度，是把「标准」与「关系」当场分开。",
           src="《吕氏春秋·去私》第四节"),
        dict(h="四　内举不避子", when="第五节", ps=[
            "国无尉，谁可为之？对曰：午可。",
            "平公曰：午非子之子邪？对曰：君问可，非问臣之子也。",
        ], dlg=[("经文", "外举不避雠，内举不避子。")],
           effect="公要同时在「外」与「内」两个方向上都过关。",
           src="《吕氏春秋·去私》第五节"),
        dict(h="五　腹䵍杀子", when="第六节", ps=[
            "腹䵍之子杀人；秦惠王曰：寡人已令吏弗诛矣。",
            "腹䵍曰：杀人者死，伤人者刑；王虽赐，不可不行墨子之法。",
        ], dlg=[("经文", "忍所私以行大义，钜子可谓公矣。")],
           effect="他杀的不是儿子，是「例外」；法一旦有例外，就不再是法。",
           src="《吕氏春秋·去私》第六节"),
        dict(h="六　庖人之喻", when="末节", ps=[
            "庖人调和而弗敢食，故可以为庖。",
            "诛暴而不私，以封天下之贤者，故可以为王伯。",
        ], dlg=[("经文", "若使庖人调和而食之，则不可以为庖矣。")],
           effect="厨子偷吃，菜就不够；掌权者自取，公器就不够。",
           src="《吕氏春秋·去私》末节"),
    ],
    tl=[("一", "四无私"), ("二", "六禁重"), ("三", "举雠"), ("四", "举子"), ("五", "杀子"), ("六", "庖人")],
    tlhead="一线 · 一路下降：私的范围一路缩小，去私的难度一路加大",
    after="从天地四无私，降到六禁重，降到尧舜传贤，降到祁黄羊两举，最后降到腹䵍杀子与厨子不敢吃。越是贴身，越难；越难，越见「公」的成色。",
    howto=["「行其德而万物得遂长」可当一句检验：我的「公」，有没有让别人长得更好？",
           "「六禁重」可当一张节制清单：声、色、衣、香、味、室，各问一句「过了吗」。",
           "「君问可，非问臣之雠也」可当一条职业准则：被问「谁合适」时，不许带入私谊。",
           "「外举不避雠，内举不避子」可当一次双向自查：对仇，我苛刻了吗？对亲，我宽容了吗？",
           "腹䵍杀子可当一句提醒：破了例的法，就不再是法。",
           "「庖人调和而弗敢食」可当一条权力戒律：手中有器的人，不许先取一份。",],
    foot="本书按：本篇与《贵公》为十二纪「春」的政治伦理双璧；以墨家之「法」证「公」，是杂家取材之实证。　润泽说 道可道之吕氏春秋 · LS003",
)

DATA["ls004a"] = dict(
    title="一喻四证",
    sub="LS004　卷一 十二纪·春｜经文见《吕氏春秋·仲春纪·当染》；与《墨子·所染》同源",
    kind="论式图",
    meta=[("时", "秦统一前夜"), ("地", "秦·吕不韦门下"), ("体", "六段·一喻四证"), ("眼", "墨子叹染·四王·五霸六君·行理生于当染")],
    acts=[
        dict(h="一　墨子叹染", when="开篇", ps=[
            "墨子见染素丝者而叹曰：染於苍则苍，染於黄则黄。",
            "所以入者变，其色亦变，五入而以为五色矣。",
        ], dlg=[("经文", "故染不可不慎也。")],
           effect="叹的不是丝，是「染」这件事不可回头。",
           src="《吕氏春秋·当染》第一节"),
        dict(h="二　四王染当", when="第二节", ps=[
            "舜染於许由、伯阳，禹染於皋陶、伯益，汤染於伊尹、仲虺，武王染於太公望、周公旦。",
            "所染当，故王天下，功名蔽天地。",
        ], dlg=[("经文", "举天下之仁义显人，必称此四王者。")],
           effect="「所染当」三字，是四王之所以为四王的唯一理由。",
           src="《吕氏春秋·当染》第二节"),
        dict(h="三　四王染不当", when="第三节", ps=[
            "桀染於干辛、岐踵戎，纣染於崇侯、恶来；厉王、幽王亦然。",
            "所染不当，故国残身死，为天下僇。",
        ], dlg=[("经文", "举天下之不义辱人，必称此四王者。")],
           effect="同一个「必称」，正反两面——染什么，就成什么。",
           src="《吕氏春秋·当染》第三节"),
        dict(h="四　五霸六君", when="第四至五节", ps=[
            "齐桓染於管仲、鲍叔；晋文染於咎犯、郄偃；荆庄、阖庐、勾践皆染当。",
            "六君所染不当：国皆残亡，宗庙不血食，绝其后类。",
        ], dlg=[("经文", "非不重其国、爱其身也，所染不当也。")],
           effect="六君不是不爱其国，是爱错了人——「爱」不能替代「择」。",
           src="《吕氏春秋·当染》第四至五节"),
        dict(h="五　行理生于当染", when="第六节", ps=[
            "凡为君，非为君而因荣也，非为君而因安也，以为行理也。",
            "古之善为君者，劳於论人而佚於官事，得其经也。",
        ], dlg=[("经文", "所染不当，理奚由至？")],
           effect="君位不是奖品，是岗位；力气该花在择人，不在理事。",
           src="《吕氏春秋·当染》第六节"),
        dict(h="六　二士与后学", when="末节", ps=[
            "孔子学於老聃、孟苏、夔靖叔；墨子学於史角之后。",
            "无爵位以显人，无赏禄以利人，而举天下显荣者必称此二士。",
        ], dlg=[("经文", "皆所染者得当也。")],
           effect="位可夺，染不可夺——显荣的根不在爵禄。",
           src="《吕氏春秋·当染》末节"),
    ],
    tl=[("一", "叹染"), ("二", "四王当"), ("三", "四王否"), ("四", "五霸"), ("五", "六君"), ("六", "行理"), ("七", "二士")],
    tlhead="一线 · 从一束素丝，推到一个国，再推到一个人",
    after="以墨子叹染立喻，四组史例作证（四王当／四王不当／五霸／六君），中以「行理生于当染」立论，末以孔墨二士与后学收束——染的对象在变，理没变。",
    howto=["「染不可不慎」可当一句自省：我每天听谁、看谁、跟谁吃饭？",
           "「五入而以为五色」可当一条警觉：染上去就下不来，所以「早择」胜过「后改」。",
           "「非为君而因荣也」可当一句岗位观：位置不是奖品，是职责。",
           "「劳於论人而佚於官事」可当一条管理术：力气先花在择人。",
           "「所染不当，理奚由至」可当一次复盘：事情不成，是人不对，还是法不对？",
           "「无爵位以显人」可当一句安慰：真正的显，不在位子上。",],
    foot="本书按：本篇与《墨子·所染》文字大同，是杂家「兼采墨学」最直白的标本；「五霸」「六君」名单亦见战国晚期史观。　润泽说 道可道之吕氏春秋 · LS004",
)

DATA["ls005a"] = dict(
    title="去害三组",
    sub="LS005　卷一 十二纪·春｜经文见《吕氏春秋·季春纪·尽数》",
    kind="论式图",
    meta=[("时", "秦统一前夜"), ("地", "秦·吕不韦门下"), ("体", "五段·养生论"), ("眼", "利害同源·毕数·去害三位·流水不腐·去火")],
    acts=[
        dict(h="一　利害同源", when="开篇", ps=[
            "天生阴阳、寒暑、燥湿、四时之化、万物之变，莫不为利，莫不为害。",
            "圣人察阴阳之宜，辨万物之利以便生，故精神安乎形。",
        ], dlg=[("经文", "莫不为利，莫不为害。")],
           effect="没有一味纯利，也没有一味纯害——所以养生的第一件事是「辨」，不是「补」。",
           src="《吕氏春秋·尽数》第一节"),
        dict(h="二　毕其数", when="第二节", ps=[
            "长也者，非短而续之也，毕其数也。",
            "毕数之务，在乎去害。",
        ], dlg=[("经文", "非短而续之也，毕其数也。")],
           effect="长寿不是把短的拉长，是把本数走完——养生从加法改成减法。",
           src="《吕氏春秋·尽数》第二节"),
        dict(h="三　三组去害", when="第三节", ps=[
            "大甘大酸大苦大辛大咸，五者充形则生害矣。",
            "大喜大怒大忧大恐大哀，五者接神则生害矣。",
            "大寒大热大燥大湿大风大霖大雾，七者动精则生害矣。",
        ], dlg=[("经文", "知本则疾无由至矣。")],
           effect="伤形、伤神、伤精——三层，一一对位。",
           src="《吕氏春秋·尽数》第三节"),
        dict(h="四　流水不腐", when="第五节", ps=[
            "流水不腐，户枢不蠹，动也。形气亦然。",
            "形不动则精不流，精不流则气郁。",
        ], dlg=[("经文", "郁处头则为肿、为风，处耳则为挶、为聋。")],
           effect="病从「郁」起，郁从「不动」起——不是用坏了，是搁坏了。",
           src="《吕氏春秋·尽数》第五节"),
        dict(h="五　去火不止沸", when="末节", ps=[
            "今世上卜筮祷祠，故疾病愈来。譬之若射者，射而不中，反修于招。",
            "夫以汤止沸，沸愈不止，去其火则止矣。",
        ], dlg=[("经文", "故巫医毒药，逐除治之……为其末也。")],
           effect="治病要去找「火」，不是去压「沸」；求神是修靶子，不是练射。",
           src="《吕氏春秋·尽数》末节"),
    ],
    tl=[("一", "利害同源"), ("二", "毕数"), ("三", "去害"), ("四", "动"), ("五", "去火")],
    tlhead="一线 · 从「辨」到「减」，从「动」到「去火」",
    after="先立「利害同源」，再定「毕数非续短」，再列三组去害（形、神、精），再以「流水不腐」言动，末以「去火」破祷祈——一路由理入身，由身入法。",
    howto=["「莫不为利，莫不为害」可当一句饮食观：先问「过没过」，别问「补不补」。",
           "「毕其数也」可当一句寿命观：不求多活，先不少活。",
           "三组去害可当一张自查表：味过吗？情过吗？环境过吗？",
           "「流水不腐」可当一条日常：每天让身体「流」一次。",
           "「气郁则百病」可当一句提醒：身上的病，常从「憋住」开始。",
           "「去其火则止矣」可当一种方法：先找因，再压果。",],
    foot="本书按：本篇为战国晚期养生学之集成，精气之说近《管子·内业》，非卜筮之论近《墨子·非命》。　润泽说 道可道之吕氏春秋 · LS005",
)

DATA["ls006a"] = dict(
    title="不学与尊师",
    sub="LS006　卷二 十二纪·夏｜经文见《吕氏春秋·孟夏纪·劝学》",
    kind="论式图",
    meta=[("时", "秦统一前夜"), ("地", "秦·吕不韦门下"), ("体", "六段·劝学论"), ("眼", "忠孝生于不学·在右则右重·争于道·四条不听·兑之")],
    acts=[
        dict(h="一　两头落空", when="开篇", ps=[
            "忠孝，人君人亲之所甚欲也；显荣，人子人臣之所甚愿也。",
            "然而人君人亲不得其所欲，人子人臣不得其所愿。",
        ], dlg=[("经文", "不知理义，生於不学。")],
           effect="两边都在要果，没人去种因；因就是学。",
           src="《吕氏春秋·劝学》第一节"),
        dict(h="二　在右则右重", when="第二节", ps=[
            "圣人之所在，则天下理焉。",
            "在右则右重，在左则左重，是故古之圣王未有不尊师者也。",
        ], dlg=[("经文", "尊师则不论其贵贱贫富矣。")],
           effect="重的不是位置，是人；所以尊师不问贵贱贫富。",
           src="《吕氏春秋·劝学》第二节"),
        dict(h="三　争于道", when="第三节", ps=[
            "师之教也，不争轻重尊卑贫富，而争於道。",
            "其人苟可，其事无不可。",
        ], dlg=[("经文", "圣人生於疾学。")],
           effect="师与人之间，只争一件事：道在不在。",
           src="《吕氏春秋·劝学》第三节"),
        dict(h="四　四条不听", when="第四节", ps=[
            "往教者不化，召师者不化；自卑者不听，卑师者不听。",
            "学者处不化不听之势，而以自行，是怀腐而欲香，入水而恶濡。",
        ], dlg=[("经文", "师尊则言信矣，道论矣。")],
           effect="学是关系，不是输送；姿态不正，知识进不去。",
           src="《吕氏春秋·劝学》第四节"),
        dict(h="五　兑之非说之", when="第五节", ps=[
            "凡说者，兑之也，非说之也。今世之说者，多弗能兑，而反说之。",
            "弗能兑而反说，是拯溺而垂之以石，救病而饮之以堇。",
        ], dlg=[("经文", "使世益乱、不肖主重惑者，从此生矣。")],
           effect="让人高兴不等于让人明白；明白而不快，胜过快而不明。",
           src="《吕氏春秋·劝学》第五节"),
        dict(h="六　胜理行义", when="末段", ps=[
            "为师之务，在於胜理，在於行义。理胜义立则位尊矣。",
            "曾点信子，颜渊不死——事师犹事父。",
        ], dlg=[("经文", "师必胜理行义然後尊。")],
           effect="师的尊，不是给的，是挣的；挣法是理与义。",
           src="《吕氏春秋·劝学》末段"),
    ],
    tl=[("一", "两头空"), ("二", "右重"), ("三", "争道"), ("四", "四不听"), ("五", "兑之"), ("六", "胜理")],
    tlhead="一线 · 从「君欲忠孝而不得」，收到「颜回不敢死」",
    after="以大问题起（忠孝显荣皆落空），一路收到小事（颜渊「子在，回何敢死」）——大问题，小答案：去学，去尊师。",
    howto=["「不知理义，生於不学」可当一句诊断：家里的事不顺，先问「谁没学」。",
           "「在右则右重」可当一句自问：我在场，这地方是变重了还是变轻了？",
           "「不争尊卑贫富，而争于道」可当一条择师标准：只看他有没有道。",
           "「往教者不化」可当一条教学戒：先建关系，再送知识。",
           "「怀腐而欲香」可当一句自查：我在求一个与我所作相反的结果吗？",
           "「兑之非说之」可当一条表达戒：我要人明白，还是要人叫好？",],
    foot="本书按：本篇与《荀子·劝学》《礼记·学记》同题同旨，而归宿在「理义」与「尊师」，是杂家调和儒门之证。　润泽说 道可道之吕氏春秋 · LS006",
)

DATA["ls007a"] = dict(
    title="十七师与六人",
    sub="LS007　卷二 十二纪·夏｜经文见《吕氏春秋·孟夏纪·尊师》",
    kind="论式图",
    meta=[("时", "秦统一前夜"), ("地", "秦·吕不韦门下"), ("体", "八段·尊师论"), ("眼", "十圣六贤皆有师·学非能益·六人由辱而显·尊师三重·背与叛")],
    acts=[
        dict(h="一　十圣六贤皆有师", when="开篇", ps=[
            "神农师悉诸，黄帝师大挠……越王勾践师范蠡、大夫种。",
            "此十圣人、六贤者未有不尊师者也。",
        ], dlg=[("经文", "今尊不至於帝，智不至於圣，而欲无尊师，奚由至哉？")],
           effect="名单本身就是论据：越是高的人，越有师。",
           src="《吕氏春秋·尊师》第一节"),
        dict(h="二　学非能益", when="第二节", ps=[
            "耳可以闻，不学，其闻不若聋；目可以见，不学，其见不若盲。",
            "口可以言，不学，其言不若爽；心可以知，不学，其知不若狂。",
        ], dlg=[("经文", "故凡学，非能益也，达天性也。")],
           effect="学不是往里装，是把本来有的通出来——不是缺，是不通。",
           src="《吕氏春秋·尊师》第二节"),
        dict(h="三　六人由辱而显", when="第三节", ps=[
            "子张，鲁之鄙家；颜涿聚，梁父之大盗；段干木，晋国之大驵。",
            "高何、县子石，齐国之暴者；索卢参，东方之钜狡。",
        ], dlg=[("经文", "此六人者，刑戮死辱之人也……此得之於学也。")],
           effect="六个人，六种「本该完蛋」的出身，学而成名士显人。",
           src="《吕氏春秋·尊师》第三节"),
        dict(h="四　学之法", when="第四节", ps=[
            "凡学，必务进业，心则无营。",
            "疾讽诵，谨司闻，观欢愉，问书意……得之无矜，失之无惭，必反其本。",
        ], dlg=[("经文", "必反其本。")],
           effect="十四个动作，从「诵」到「辨」到「返本」——学是有工序的。",
           src="《吕氏春秋·尊师》第四节"),
        dict(h="五　尊师三重", when="第五节", ps=[
            "生则谨养，养心为贵；死则敬祭，时节为务。",
            "治唐圃，疾灌浸……视舆马，慎驾御……必恭敬，和颜色。",
        ], dlg=[("经文", "此所以尊师也。")],
           effect="尊不是磕头，是干活；三张清单，把「敬」翻译成「做」。",
           src="《吕氏春秋·尊师》第五节"),
        dict(h="六　背与叛", when="第六节", ps=[
            "说义必称师以论道，听从必尽力以光明。",
            "听从不尽力，命之曰背；说义不称师，命之曰叛。",
        ], dlg=[("经文", "背叛之人，贤主弗内之於朝，君子不与交友。")],
           effect="学不是拿走，是接上；不用力是背，不提师是叛。",
           src="《吕氏春秋·尊师》第六节"),
        dict(h="七　教为义大", when="末段", ps=[
            "义之大者，莫大於利人，利人莫大於教；知之盛者，莫大於成身，成身莫大於学。",
            "子贡问：后世将何以称夫子？孔子曰：好学而不厌，好教而不倦。",
        ], dlg=[("经文", "其惟此邪！")],
           effect="孔子给自己留的评语只有两句：学不厌，教不倦。",
           src="《吕氏春秋·尊师》末段"),
    ],
    tl=[("一", "十七师"), ("二", "达天性"), ("三", "六人"), ("四", "学法"), ("五", "尊三重"), ("六", "叛"), ("七", "教为义")],
    tlhead="一线 · 从一张名单，降到一张清单，再抬到一句自评",
    after="以十七师立证，以「不学不如聋盲」立义，以六人立效，以学法与尊师三重立法，以背叛立戒，末以孔子自评收顶。",
    howto=["「未有不尊师者」可当一句自省：我这一行，比我高的人都在跟谁学？",
           "「其闻不若聋」可当一句信息戒：听得太多而不学，等于聋。",
           "「学非能益，达天性」可当一句学习观：先问「我本来会什么」，再问「我要装什么」。",
           "「得之无矜，失之无惭」可当一条心态：得不夸，失不羞。",
           "「听从不尽力曰背」可当一条自警：学了不用，等于白拿。",
           "「说义不称师曰叛」可当一条学术戒：引人不标出处，就是叛。",],
    foot="本书按：本篇十七师谱系与《韩诗外传》《说苑》互有异同；「学非能益，达天性也」为杂家自铸之论。　润泽说 道可道之吕氏春秋 · LS007",
)

if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
