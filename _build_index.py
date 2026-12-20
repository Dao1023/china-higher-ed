# -*- coding: utf-8 -*-
"""《中国高校的现状与未来》公开版目录生成器 —— 三层 22 章。"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))

LAYERS = [
    ("I", "国内变化", "我们站在哪：外面在变，里面也在变", [
        ("国际形势", [
            ("报告12.5-高血压大战低血糖.html", "中美宏观对峙：高血压遇上低血糖", "双曲线对峙"),
            ("报告12.1-中日相似性.html", "中日相似性：像的是资产负债表，不像的是价格", "纸白统计年鉴"),
            ("报告12.2-中美相似性.html", "中美相似性：像的是资本回报与劳动回报脱钩", "深夜政策简报"),
        ]),
        ("经济", [
            ("报告12.6-中国alpha.html", "中国 alpha：价格回来了，需求没有", "对账台"),
            ("报告12.7-中国beta.html", "中国 beta：规划里写得最实的三档增量", "规划仪表盘"),
        ]),
        ("财政与政府", [
            ("报告6-政府之手.html", "政府之手：财政断奶的五步，比人口先到", "Bloomberg 终端"),
        ]),
        ("人口与社会", [
            ("报告4-人口结构.html", "人口结构：五年腰斩，和它之后的三十年", "数据新闻"),
            ("报告12.3-日子怎么变.html", "日子怎么变：房子、饭碗、婚育、孩子、老人、心里", "生活档案"),
            ("报告12.4-往后十年.html", "往后十年：什么变贵、什么变便宜、什么消失", "价目牌"),
        ]),
    ]),
    ("II", "AI 变革", "技术在改的不是职业，是职业的入口", [
        ("技术判断", [
            ("报告5-AI冲击.html", "AI 是拆墙机，不是替代者", "暗黑拆墙机"),
            ("报告5-1-旗舰报告综述.html", "全球旗舰报告综述：共识在哪里、分歧在哪里", "机构仪表盘"),
        ]),
        ("岗位与替代", [
            ("报告13-AI岗位分布.html", "AI 行业岗位分布：2,110 条 JD 说的事", "岗位扫描仪"),
            ("报告13.1-AI可替代性.html", "谁在消失：十类名单里，只有三类有强证据", "证据分级册"),
            ("报告13.2-数据采购单.html", "数据采购单：哪些行业被标价了", "报关单"),
        ]),
    ]),
    ("III", "行业变化", "高校会怎么分，科研的钱怎么走", [
        ("高校", [
            ("报告1-宏观判决书.html", "高校三类分化：不是分层，是系统性出清", "判决书"),
            ("报告2-需求潮汐.html", "应用型教师需求潮汐：2028–2030 是顶", "FT 数据新闻"),
            ("报告3-岗位市场.html", "岗位市场：安家费是带钩子的编制", "杂志特刊"),
            ("附录2-招聘编年史.html", "招聘编年史：2018–2026，十二所学校", "交互时间轴"),
            ("报告11-职本读博路径.html", "职本读博：定向这条路，对理工科基本关门", "路径审计"),
            ("报告10-教育行业.html", "教育行业：同一个“教师”，三个价", "学校年鉴"),
        ]),
        ("科研", [
            ("报告5-2-科研界断裂.html", "科研界三个断裂：抢跑、评审、人力管道", "三联特稿"),
            ("报告14-科研体系.html", "科研体系：钱、帽子、人", "经费审计底稿"),
        ]),
    ]),
]

ROUTES = [
    ("30 分钟", "先看三篇，建立全貌", ["报告1-宏观判决书.html", "报告12.3-日子怎么变.html", "报告5-AI冲击.html"]),
    ("一个下午", "把大环境看清：钱、人、产业、技术", ["报告12.5-高血压大战低血糖.html", "报告12.6-中国alpha.html", "报告12.7-中国beta.html", "报告4-人口结构.html"]),
    ("关心高校与科研", "从高校到科研的钱和人", ["报告2-需求潮汐.html", "报告5-2-科研界断裂.html", "报告14-科研体系.html"]),
]

NAMES = {fn for _, _, _, subs in LAYERS for _, items in subs for fn, *_ in items}


def check():
    have = {f for f in os.listdir(HERE) if f.endswith(".html") and f != "index.html"}
    return sorted(NAMES - have), sorted(have - NAMES)


CSS = """
:root{--paper:#FAF7F0;--ink:#1B1A17;--muted:#6F6A5E;--rule:#DCD5C4;--red:#9C3A2E;--gold:#A67A2E;--serif:"Songti SC","Noto Serif SC","Source Han Serif SC",Georgia,serif;--sans:"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;--mono:ui-monospace,"Cascadia Mono",Consolas,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--serif);font-size:17px;line-height:1.75;background-image:radial-gradient(#E9E3D3 1px,transparent 1px);background-size:28px 28px}
a{color:inherit;text-decoration:none}
.wrap{max-width:1080px;margin:0 auto;padding:0 28px 80px}
.cover{padding:72px 0 26px;border-bottom:1px solid var(--rule)}
.kicker{font-family:var(--mono);font-size:11px;letter-spacing:.22em;color:var(--gold);text-transform:uppercase}
h1{font-size:46px;line-height:1.15;margin:14px 0 8px;letter-spacing:.02em}
.sub{font-size:18px;color:var(--muted);margin:0 0 22px}
.meta{font-family:var(--mono);font-size:12px;color:var(--muted);letter-spacing:.06em}
.meta b{color:var(--red);font-weight:600}
.routes{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--rule);margin:0 0 8px}
.route{padding:24px 22px 22px;border-right:1px solid var(--rule)}
.route:last-child{border-right:0}
.route h4{margin:0 0 4px;font-size:16px}
.route p{margin:0 0 10px;font-size:13px;color:var(--muted);line-height:1.6}
.route .rl{font-family:var(--mono);font-size:11px;line-height:1.9;color:var(--red);word-break:break-all}
.main{display:grid;grid-template-columns:150px 1fr;gap:44px;align-items:start}
nav{position:sticky;top:28px;padding-top:44px}
nav a{display:block;font-size:13px;padding:9px 0;color:var(--muted);border-bottom:1px dotted var(--rule)}
nav a b{font-family:var(--mono);color:var(--red);margin-right:8px;font-size:11px;letter-spacing:.1em}
nav a:hover{color:var(--ink)}
.layer{padding-top:52px}
.lhead{border-top:2px solid var(--ink);padding-top:14px;margin-bottom:6px}
.roman{font-family:var(--mono);font-size:11px;letter-spacing:.3em;color:var(--red)}
.layer h2{font-size:30px;margin:2px 0 6px;letter-spacing:.04em}
.cnt{font-family:var(--mono);font-size:11px;color:#B0A894;letter-spacing:.14em;margin-left:14px;vertical-align:6px}
.ltag{margin:0 0 26px;color:var(--muted);font-size:14px}
.angle{font-size:12px;letter-spacing:.24em;color:var(--gold);margin:26px 0 4px;font-weight:400;font-family:var(--sans)}
.angle .dot{display:inline-block;width:6px;height:6px;background:var(--red);margin-right:10px;vertical-align:2px;border-radius:50%}
.ch{display:flex;align-items:baseline;gap:12px;padding:11px 0 10px;border-bottom:1px solid #EDE7DA}
.ch:hover{background:#F5F0E4}
.ch:hover .ttl{color:var(--red)}
.num{font-family:var(--mono);font-size:12px;color:var(--gold);width:22px;flex:0 0 22px;letter-spacing:.05em}
.ttl{font-size:17px;flex:0 1 auto;transition:color .15s}
.lead{flex:1 1 20px;border-bottom:1px dotted #C9C0AB;transform:translateY(-4px);min-width:16px}
.tag{font-family:var(--mono);font-size:10.5px;color:var(--muted);letter-spacing:.04em;white-space:nowrap;flex:0 0 auto}
.tail{margin-top:64px;border-top:2px solid var(--ink);padding-top:16px;font-size:13px;color:var(--muted);font-family:var(--sans);line-height:1.85}
.tail h3{font-family:var(--serif);color:var(--ink);font-size:17px;margin:0 0 8px}
.tail b{color:var(--ink)}
.gh{font-family:var(--mono);font-size:11px;color:var(--muted)}
@media (max-width:820px){
 h1{font-size:32px}.sub{font-size:15px}.wrap{padding:0 18px 60px}
 .main{grid-template-columns:1fr;gap:0}
 nav{position:static;padding:18px 0 0;display:flex;flex-wrap:wrap}
 nav a{border:0;padding:6px 14px 6px 0;font-size:12px}
 .routes{grid-template-columns:1fr}.route{border-right:0;border-bottom:1px solid var(--rule);padding:16px 0}
 .layer h2{font-size:23px}
 .ch{flex-wrap:wrap;gap:6px 10px}.ttl{flex:1 1 100%;order:2;font-size:16px}
 .lead{order:3;flex:1 1 40px}.tag{order:4}
}
@media print{nav{display:none}.main{grid-template-columns:1fr}body{background:#fff}}
"""


def build():
    n = 0
    parts = []
    for roman, title, tagline, subs in LAYERS:
        rows = []
        for subname, items in subs:
            rows.append('<h3 class="angle"><span class="dot"></span>%s</h3>' % subname)
            for fn, ttl, tag in items:
                n += 1
                rows.append(
                    '<a class="ch" href="%s"><span class="num">%02d</span>'
                    '<span class="ttl">%s</span><span class="lead" aria-hidden="true"></span>'
                    '<span class="tag">%s</span></a>' % (fn, n, ttl, tag)
                )
        cnt = sum(len(items) for _, items in subs)
        parts.append(
            '<section id="L%s" class="layer"><div class="lhead">'
            '<span class="roman">%s</span><h2>%s<span class="cnt">%d 篇</span></h2><p class="ltag">%s</p></div>%s</section>'
            % (roman, roman, title, cnt, tagline, "".join(rows))
        )
    route_html = []
    for title, desc, fns in ROUTES:
        links = " · ".join(
            '<a href="%s">%s</a>' % (f, f.replace(".html", "").replace("报告", "").replace("-", " "))
            for f in fns
        )
        route_html.append('<div class="route"><h4>%s</h4><p>%s</p><div class="rl">%s</div></div>' % (title, desc, links))
    nav = "".join('<a href="#L%s"><b>%s</b>%s</a>' % (r, r, t) for r, t, _, _ in LAYERS)
    total = sum(len(items) for _, _, _, subs in LAYERS for _, items in subs)
    tail = """
<div class="tail">
<h3>怎么读这套报告</h3>
<p><b>三层</b>是骨架：I 国内变化从国际形势讲起（价格、债务、就业都被外面牵着），再讲钱、人、社会；II AI 变革单独成层，讲技术与岗位；III 行业变化只讲与高校、科研有关的行业。<b>同一层里的角度可以互相矛盾</b>，矛盾处各篇留了裁决。<br>
每篇独立成文，可以任意跳读。证据一律分级标注（硬数据 / 机构测算 / 作者估算），查不到的一律写【未获取】并附查证渠道。<br>
<b>数据截止 2026-12-08。</b>全部文章为静态页面，无外部脚本、无跟踪。</p>
</div>""" % ()
    return """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>中国高校的现状与未来 · 目录</title>
<style>%s</style></head><body><div class="wrap">
<header class="cover">
  <div class="kicker">A research collection · 2026</div>
  <h1>中国高校的现状与未来</h1>
  <p class="sub">二十二篇独立调查：人口、财政、政策与 AI，如何一起改写一个体系</p>
  <div class="meta"><b>%d</b> 篇 · <b>3</b> 层 · 末次更新 2026-12-08</div>
</header>
<section class="routes">%s</section>
<div class="main">
<nav>%s</nav>
<main>%s%s
</main></div></div></body></html>""" % (CSS, total, "".join(route_html), nav, "".join(parts), tail)


if __name__ == "__main__":
    miss, orphan = check()
    print("missing:", miss)
    print("orphan:", orphan)
    html = build()
    with io.open(os.path.join(HERE, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("bytes:", len(html.encode("utf-8")), "chapters:", html.count('class="ch"'))
