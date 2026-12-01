# -*- coding: utf-8 -*-
"""从 PROMPT_MASTER.md + capabilities.json 生成单文件 gallery.html

用法：
    python -X utf8 build_gallery.py
输出：
    gallery.html（内嵌全部数据，双击即可用，无需服务器）

配图约定：
    images/<条目编号>.<jpg|png|webp|jpeg>
    例如 images/midjourney-31.jpg；没有图自动显示占位，不影响使用。
"""
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
MASTER = os.path.join(BASE, "PROMPT_MASTER.md")
CAPS = os.path.join(BASE, "capabilities.json")
OUT = os.path.join(BASE, "gallery.html")

CAT_MAP = {
    "renwu": "人物", "changjing": "场景", "goutu": "构图", "zhoubian": "周边",
    "texiao": "特效", "chahua": "插画", "zhuanyi": "转译", "gongju": "工具",
}

CAT_ORDER = ["人物", "场景", "构图", "周边", "特效", "插画", "转译", "工具"]


def parse_master(text):
    entries, cat = [], None
    marks = list(re.finditer(r'<a id="([a-z]+)(?:-(\d+))?"></a>', text))
    for i, m in enumerate(marks):
        key, num = m.group(1), m.group(2)
        if num is None:
            cat = CAT_MAP.get(key)
            continue
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        seg = text[m.end():end]
        tm = re.search(r"### (.+)", seg)
        if not tm:
            continue
        title = tm.group(1).strip()
        rest = re.split(r"(?m)^## (?:跨引用说明|附：)", seg[tm.end():])[0].strip()
        meta, body = [], []
        for line in rest.split("\n"):
            if line.startswith("> ") and not body:
                meta.append(line[2:].strip())
            elif line.strip():
                body.append(line)
        entries.append({
            "id": "%s-%s" % (key, num),
            "cat": cat,
            "title": title,
            "meta": meta,
            "prompt": "\n".join(body).strip(),
        })
    return entries


def main():
    entries = parse_master(open(MASTER, encoding="utf-8").read())
    caps = {}
    if os.path.exists(CAPS):
        cj = json.load(open(CAPS, encoding="utf-8"))
        caps = {e["id"]: e.get("tags", {}) for e in cj.get("entries", [])}

    for e in entries:
        t = caps.get(e["id"], {})
        e["tags"] = {
            "use": t.get("用途", []),
            "tex": t.get("质感", []),
            "cap": t.get("能力", []),
            "model": t.get("模型", []),
        }
        use = next((m.split("：", 1)[1] for m in e["meta"] if m.startswith("用途")), "")
        clean = re.sub(r"(?m)^\s*(#{1,6}\s*|>\s*|[-*+]\s*)", "", e["prompt"])
        clean = re.sub(r"\s+", " ", clean).strip()
        if not use.strip():
            mm = re.search(r"用途[：:]\s*", clean)
            if mm:
                clean = clean[mm.end():]
        e["brief"] = (use.strip() or clean)[:110]
        e["display_title"] = re.sub(r"（原[^）]*）\s*$", "", e["title"]).strip()

    def sort_key(x):
        key = x["id"].rsplit("-", 1)
        num = int(key[1]) if len(key) > 1 and key[1].isdigit() else 0
        return (CAT_ORDER.index(x["cat"]) if x["cat"] in CAT_ORDER else 99, key[0], num)

    entries.sort(key=sort_key)
    payload = json.dumps(entries, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.replace("__DATA__", payload).replace("__TOTAL__", str(len(entries)))
    open(OUT, "w", encoding="utf-8", newline="\n").write(html)
    print("saved:", OUT)
    print("entries:", len(entries))
    print("size: %.0f KB" % (os.path.getsize(OUT) / 1024))


TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>提示词库 · 看图选词</title>
<style>
:root{
  --bg:#f7f6f3; --card:#fff; --ink:#1c1b19; --ink2:#5f5c56; --ink3:#767168;
  --line:#e3e0d8; --accent:#8a6a3b; --accent-soft:#f0e7d8; --accent-line:#d9c9ad;
  --shadow:0 1px 2px rgba(28,27,25,.05), 0 8px 24px rgba(28,27,25,.07);
  /* 间距只用这四档，避免各处 8/10/12/16 混用 */
  --s1:6px; --s2:10px; --s3:16px; --s4:22px;
  /* 圆角只用两档：小控件 / 容器 */
  --r-sm:8px; --r-lg:12px;
  /* 字号四档：正文 / 次要 / 标注 / 标题 */
  --fs-body:13.5px; --fs-sm:12.5px; --fs-xs:11px; --fs-title:15px;
}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:var(--r-sm)}
@media (prefers-reduced-motion:reduce){
  *{transition:none!important;animation:none!important}
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
@keyframes rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
body{background:
    repeating-linear-gradient(0deg,rgba(28,27,25,.012) 0 1px,transparent 1px 3px),
    var(--bg);
  color:var(--ink);
  font:14px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  -webkit-font-smoothing:antialiased}
header{position:sticky;top:0;z-index:30;background:rgba(247,246,243,.94);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.hwrap{max-width:1440px;margin:0 auto;padding:10px var(--s4) 0}
.htop{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
h1{font-size:17px;margin:0;font-weight:650;letter-spacing:.2px}
.sub{color:var(--ink3);font-size:12.5px}
.tabs{margin-left:auto;display:flex;gap:6px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:3px}
.tab{border:none;background:none;color:var(--ink2);padding:5px 14px;border-radius:999px;cursor:pointer;font-size:13px;font-family:inherit}
.tab[aria-selected="true"]{background:var(--ink);color:#fff}
.steps{display:flex;gap:14px;align-items:center;flex-wrap:wrap;padding:7px 0 5px;
  overflow:hidden;transition:max-height .22s ease,opacity .18s ease,padding .22s ease;
  max-height:60px;opacity:1}
.steps.hide{max-height:0;opacity:0;padding-top:0;padding-bottom:0}
.step{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--ink2)}
.step b{width:17px;height:17px;border-radius:50%;background:var(--accent-soft);color:#7a5a30;
  font-size:10px;display:inline-flex;align-items:center;justify-content:center;font-weight:700;flex:none}
.step em{font-style:normal;color:var(--ink3);font-size:12px}
.bar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:0 0 10px}
input[type=search]{flex:1 1 220px;min-width:160px;padding:7px 12px;border:1px solid var(--line);border-radius:var(--r-sm);
  background:#fff;font-size:13.5px;font-family:inherit;color:var(--ink);outline:none}
input[type=search]:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.chips{display:flex;gap:5px;flex-wrap:wrap}
.chip{border:1px solid var(--line);background:#fff;color:var(--ink2);padding:4px 10px;border-radius:999px;
  cursor:pointer;font-size:12.5px;white-space:nowrap;font-family:inherit}
.chip i{font-style:normal;color:var(--ink3);margin-left:4px;font-size:10.5px}
.chip[aria-pressed="true"]{background:var(--accent-soft);border-color:var(--accent-line);color:#6b4f26}
.chip[aria-pressed="true"] i{color:#8a6a3b}
.fbtn{border:1px solid var(--line);background:#fff;color:var(--ink2);padding:6px 12px;border-radius:var(--r-sm);
  cursor:pointer;font-size:12.5px;font-family:inherit;white-space:nowrap}
.fbtn[aria-expanded="true"]{background:var(--accent-soft);border-color:var(--accent-line);color:#6b4f26}
.count{color:var(--ink3);font-size:12.5px;white-space:nowrap}
.fpanel{display:none;border-top:1px solid var(--line);padding:8px 0 6px}
.fpanel.on{display:block}
.fgroup{display:flex;gap:10px;align-items:flex-start;padding:4px 0}
.flabel{flex:none;width:46px;color:var(--ink3);font-size:12px;padding-top:5px}
.activebar{display:none;gap:8px;align-items:center;flex-wrap:wrap;font-size:12px;color:var(--ink3);padding:0 0 8px}
.activebar.on{display:flex}
.clearbtn{border:none;background:none;color:var(--accent);cursor:pointer;font-size:12px;text-decoration:underline;font-family:inherit}
main{max-width:1440px;margin:0 auto;padding:var(--s3) var(--s4) 64px}
.layout{display:grid;grid-template-columns:176px minmax(0,1fr);gap:var(--s3);align-items:start}
.layout.no-side{grid-template-columns:minmax(0,1fr)}
.layout.no-side .side{display:none}
.content{min-width:0}
.side{position:sticky;top:120px;display:flex;flex-direction:column;gap:1px;
  background:#fbfaf7;border:1px solid var(--line);border-radius:var(--r-lg);padding:10px 8px 12px}
.side::before{content:"大类";display:block;font-size:10.5px;letter-spacing:.14em;color:var(--ink3);
  padding:2px 10px 8px}
.snav{display:flex;align-items:center;gap:8px;padding:7px 10px;border-radius:var(--r-sm);
  border:1px solid transparent;background:none;cursor:pointer;font:inherit;color:var(--ink2);
  text-align:left;width:100%;transition:background .12s}
.snav:hover{background:#f1efe9}
.snav[aria-current="true"]{background:#fff;border-color:var(--line);
  box-shadow:inset 3px 0 0 var(--dot,#8a6a3b);color:var(--ink);font-weight:600}
.snav[aria-current="true"] .num{color:#6b4f26}
.snav .dot{width:7px;height:7px;border-radius:50%;background:var(--dot,#8a6a3b);flex:none}
.snav .num{margin-left:auto;color:var(--ink3);font-size:11px}
.snav .nm{font-size:13px}
@media(max-width:900px){
  .layout{grid-template-columns:1fr}
  .side{position:static;flex-direction:row;overflow-x:auto;gap:6px;padding-bottom:4px}
  .snav{width:auto;border-left:none;border-bottom:2px solid transparent;white-space:nowrap;padding:10px 12px}
  .snav[aria-current="true"]{border-bottom-color:var(--dot,#8a6a3b)}
}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px}
.card{position:relative;background:var(--card);border:1px solid var(--line);border-radius:var(--r-lg);overflow:hidden;
  cursor:pointer;display:flex;flex-direction:column;transition:box-shadow .18s,border-color .18s}
@media (prefers-reduced-motion:no-preference){
  .card:hover{transform:translateY(-1px)}
}
.card:hover{box-shadow:0 2px 4px rgba(28,27,25,.05), 0 14px 30px rgba(28,27,25,.10)}
.card{border-left-width:3px;border-left-style:solid}
.card:hover{border-left-width:5px}
@media (prefers-reduced-motion:no-preference){
  .card{animation:rise .26s cubic-bezier(.22,.61,.36,1) both}
}
.thumb{position:relative;aspect-ratio:3/2;background:#f2f0ea;overflow:hidden;flex:none}
.thumb img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;display:block;background:#f2f0ea;z-index:1}
.ph{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;
  color:#b9b3a6;background:linear-gradient(180deg,#f6f4ee,#f1eee6)}
.ph::before{content:"";position:absolute;inset:11px;border:1px dashed #ded8cc;border-radius:7px}
.ph b{position:relative;font-family:ui-monospace,Consolas,monospace;font-size:12px;font-weight:500;
  letter-spacing:.4px;color:#b0a999}
.ph span{position:relative;font-size:10.5px;color:#c3bcae;letter-spacing:.02em}
.badge{position:absolute;top:7px;left:7px;background:rgba(255,255,255,.82);color:var(--bcol,#6b4f26);
  font-size:10.5px;padding:1px 7px;border-radius:5px;border:1px solid rgba(255,255,255,.9);
  backdrop-filter:blur(4px);letter-spacing:.02em}
.copybtn{position:absolute;top:8px;right:8px;opacity:0;transition:opacity .15s;
  background:rgba(28,27,25,.8);color:#fff;border:none;border-radius:7px;padding:4px 9px;
  font-size:11.5px;cursor:pointer;font-family:inherit}
.card:hover .copybtn,.card:focus-within .copybtn{opacity:1}
#grid .thumb{border-bottom:1px solid var(--line)}
.cbody{padding:11px 13px 13px;display:flex;flex-direction:column;gap:6px;flex:1}
.ctitle{font-size:14px;font-weight:600;line-height:1.42;min-height:2.84em;display:-webkit-box;
  -webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card mark{background:#f7e4b5;color:inherit;padding:0 1px;border-radius:2px}
.cbrief{font-size:11.5px;color:#837d74;line-height:1.58;display:-webkit-box;-webkit-line-clamp:2;
  -webkit-box-orient:vertical;overflow:hidden}
.tg{display:flex;gap:4px;flex-wrap:wrap;margin-top:auto;padding-top:7px}
.tg i{font-style:normal;font-size:11px;color:#6b4f26;background:var(--accent-soft);
  padding:1px 6px;border-radius:5px;cursor:pointer}
.tg i:hover{background:#e6d8bf}
.tid{position:absolute;right:7px;bottom:6px;font-family:ui-monospace,Consolas,monospace;
  font-size:10px;color:#aca594;background:rgba(255,255,255,.72);padding:1px 5px;border-radius:4px;
  letter-spacing:.2px;z-index:2}
.card:hover .tid{color:#7a7364;background:rgba(255,255,255,.92)}
.overlay{position:fixed;inset:0;background:rgba(24,23,21,.52);display:none;z-index:50;backdrop-filter:blur(1.5px)}
.overlay.on{display:block}
.panel{position:fixed;top:0;right:0;height:100vh;max-height:100vh;width:min(660px,92vw);background:#fff;z-index:60;
  transform:translateX(102%);transition:transform .26s cubic-bezier(.22,.61,.36,1);
  display:flex;flex-direction:column;border-left:1px solid #e6e1d6;
  box-shadow:-24px 0 60px rgba(28,27,25,.22), -2px 0 0 rgba(28,27,25,.04)}
.panel::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--panel-accent,#8a6a3b)}
.panel.on{transform:none}
.phead{padding:18px 22px 12px;border-bottom:1px solid var(--line);display:flex;gap:12px;align-items:flex-start}
.phead h2{font-size:17px;margin:0 0 5px;font-weight:600;line-height:1.55;
  font-family:"Source Han Serif SC","Noto Serif CJK SC","Songti SC","STSong",SimSun,"NSimSun",serif}
.pmeta{color:var(--ink3);font-size:12px;display:flex;align-items:center;gap:8px}
.pidmono{font-family:ui-monospace,Consolas,monospace;font-size:11.5px;color:var(--ink3)}
.catpill{font-size:11px;color:#6b4f26;background:var(--accent-soft);padding:1px 7px;border-radius:5px}
.close{margin-left:auto;border:none;background:none;font-size:22px;line-height:1;color:var(--ink3);
  cursor:pointer;padding:2px 6px}
.pbody{padding:16px 22px 26px;overflow:auto;flex:1}
.metalist{margin:0 0 16px;padding:0;list-style:none;border-left:2px solid var(--accent-soft);padding-left:14px}
.metalist li{display:grid;grid-template-columns:74px 1fr;gap:10px;font-size:12.5px;color:var(--ink2);
  margin-bottom:7px;line-height:1.65}
.metalist li b{color:var(--ink3);font-weight:500;font-size:11.5px;padding-top:1px}
.metalist li.meta-empty{display:block;color:#8d8a83;font-size:12px}
pre{margin:6px 0 0;background:#f7f5f0;border:1px solid var(--line);border-radius:var(--r-sm);padding:14px 16px;
  font:12.5px/1.85 ui-monospace,SFMono-Regular,Consolas,"Liberation Mono",monospace;
  white-space:pre-wrap;word-break:break-word;color:#26241f}
.pfoot{padding:12px 22px;border-top:1px solid var(--line);display:flex;gap:8px;align-items:center;background:#faf9f6}
button.act{border:1px solid var(--line);background:#fff;color:var(--ink);padding:6px 14px;border-radius:var(--r-sm);
  cursor:pointer;font-size:12.5px;font-family:inherit}
button.act.primary{background:var(--ink);color:#fff;border-color:var(--ink)}
button.act:hover{opacity:.9}
.hint{color:var(--ink3);font-size:12px;margin-left:auto}
.builder{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:stretch}
body.build footer{display:none}
#modeBuild{display:flex;flex-direction:column;gap:10px;height:calc(100vh - 160px);min-height:380px}
#modeBuild .builder{flex:1 1 auto;min-height:0;grid-auto-rows:1fr}
#modeBuild .builder > .box{min-height:0;display:flex;flex-direction:column}
#modeBuild #need{flex:0 0 auto;height:clamp(64px, 11vh, 92px);max-height:none}
#modeBuild #outText{flex:1 1 auto;height:auto !important;min-height:90px;max-height:none;overflow:auto}
#modeBuild .b-fb{flex:0 0 auto}
#modeBuild #fbText{height:52px;max-height:52px}
.b-need{grid-area:need}
.b-refs{grid-area:refs;min-width:0}
.b-out{grid-area:out;min-width:0;display:flex;flex-direction:column}

@media(max-width:900px){.builder{grid-template-columns:1fr}}
@media(max-width:560px){
  .hwrap{padding:8px 14px 0}
  main{padding:12px 14px 48px}
  h1{font-size:15px}
  .sub{font-size:11.5px}
  .tabs{padding:2px}
  .tab{padding:8px 12px;font-size:12px}
  .steps{gap:10px}
  .step{font-size:11.5px}
  .grid{grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
  .cbody{padding:9px 10px 10px}
  .ctitle{font-size:13px;min-height:2.6em}
  .cbrief{font-size:11px}
  .bar input[type=search]{flex:1 1 100%}
  .builder{gap:12px}
  .box{padding:11px 12px}
}
.box{background:#fff;border:1px solid var(--line);border-radius:var(--r-lg);padding:var(--s2) var(--s3)}
.box h3{margin:0 0 2px;font-size:13.5px;font-weight:650;display:flex;align-items:center;gap:7px}
.box h3 b{width:19px;height:19px;border-radius:50%;background:var(--accent-soft);color:#6b4f26;
  font-size:11px;display:inline-flex;align-items:center;justify-content:center;font-weight:700}
.box p.tip{margin:0 0 8px;color:var(--ink3);font-size:11.5px}
textarea{width:100%;min-height:70px;resize:vertical;border:1px solid var(--line);border-radius:var(--r-sm);
  padding:10px 12px;font:13px/1.7 inherit;color:var(--ink);outline:none;background:#fff}
textarea:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.picked{list-style:none;margin:0;padding:0;max-height:calc(100vh - 250px);min-height:96px;overflow:auto}
.checkbox{margin-top:var(--s3);background:#fff;border:1px solid var(--line);border-radius:var(--r-lg);
  padding:var(--s2) var(--s3)}
.checkbox summary{cursor:pointer;font-size:var(--fs-sm);font-weight:650;list-style:none;
  display:flex;align-items:center;gap:7px}
.checkbox summary::-webkit-details-marker{display:none}
.checkbox summary::before{content:"▸";color:var(--ink3);font-size:10px}
.checkbox[open] summary::before{content:"▾"}
.checkbox textarea{min-height:78px;max-height:150px;margin-top:8px;
  font-family:ui-monospace,Consolas,monospace;font-size:12px}
.checklist{list-style:none;margin:10px 0 0;padding:0;display:flex;flex-direction:column;gap:6px}
.checklist li{font-size:var(--fs-sm);display:flex;gap:8px;align-items:flex-start;line-height:1.5}
.checklist li i{flex:none;font-style:normal;width:14px;text-align:center}
.lv-ok{color:#3f6b46}.lv-warn{color:#9a5b2a}.lv-bad{color:#a33b2f}
.needex{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:8px}
.needex .exlabel{font-size:11px;color:var(--ink3);letter-spacing:.06em}
.needex button{font:inherit;font-size:11.5px;padding:3px 9px;border-radius:999px;cursor:pointer;
  border:1px solid var(--line);background:#fff;color:var(--ink2);transition:all .12s}
.needex button:hover{border-color:var(--accent);color:#6b4f26;background:var(--accent-soft)}
.needhint{margin:7px 0 0;font-size:11.5px;line-height:1.6;color:var(--ink3);min-height:16px}
.needhint b{color:#8a5a20;font-weight:600}
.needhint.ok{color:#4a6b52}
.modelsel{font:inherit;font-size:12.5px;padding:5px 8px;border:1px solid var(--line);
  border-radius:8px;background:#fff;color:var(--ink2);cursor:pointer}
.exinput{flex:1 1 120px;min-width:90px;font:inherit;font-size:12px;padding:5px 9px;
  border:1px solid var(--line);border-radius:8px;background:#fff;color:var(--ink2)}
.exinput:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft);outline:none}
.modelsel:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft);outline:none}
.b-fb{margin-top:14px}
.b-fb .fbhead{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-bottom:6px}
.b-fb .fbhead h3{margin:0}
.b-fb .fbhead .tip{margin:0}
.fbrow{display:flex;gap:10px;align-items:stretch}
.fbrow textarea{flex:1 1 auto;min-width:0;min-height:58px;max-height:110px;margin-top:0}
.fbrow .act{flex:none;align-self:flex-end;white-space:nowrap}
.stale{margin:6px 0 0;font-size:11.5px;color:#9a5b2a}
.optrow{position:relative;display:flex;align-items:center;gap:8px;margin-top:8px;font-size:12px;color:var(--ink3)}
.optlabel{font-size:var(--fs-sm)}
.aspectbtn{display:inline-flex;align-items:center;gap:7px;border:1px solid var(--line);background:#fff;
  border-radius:var(--r-sm);padding:4px 9px;font-size:var(--fs-sm);font-family:inherit;color:var(--ink);cursor:pointer}
.aspectbtn:hover{border-color:#cfc9bc}
.aspectbtn[aria-expanded="true"]{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.mini{display:inline-block;border:1.5px solid var(--ink2);border-radius:1.5px;background:#fff}
.aspectpop{display:none;position:absolute;left:0;top:calc(100% + 6px);z-index:20;background:#fff;
  border:1px solid var(--line);border-radius:var(--r-lg);padding:8px;box-shadow:var(--shadow);
  grid-template-columns:repeat(4,72px);gap:6px}
.aspectpop.on{display:grid}
.aspectopt{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;
  padding:8px 4px 6px;border:1px solid transparent;border-radius:var(--r-sm);cursor:pointer;background:none}
.aspectopt:hover{background:#faf8f4;border-color:var(--line)}
.aspectopt[aria-selected="true"]{background:var(--accent-soft);border-color:var(--accent-line)}
.aspectopt span.lbl{font-size:var(--fs-xs);color:var(--ink2)}
.aspectopt[aria-selected="true"] span.lbl{color:#6b4f26;font-weight:600}
.warnline{color:#9a5b2a;font-size:12px;margin-top:6px}
button.act[disabled]{opacity:.45;cursor:not-allowed}
@media (max-height:800px){
  .hwrap{padding-top:8px}
  .steps{padding:6px 0 4px}
  .box{padding:11px 14px}
  .box p.tip{margin-bottom:6px}
  #need{min-height:72px;max-height:100px}
  #outText{min-height:150px;max-height:330px}
  .picked{min-height:96px;max-height:calc(100vh - 215px)}
}
.picked li{display:flex;gap:8px;align-items:flex-start;padding:7px 0;border-bottom:1px dashed var(--line);
  font-size:12.5px;line-height:1.55}
.picked li:last-child{border-bottom:none}
.picked input{margin-top:3px;flex:none}
.picked .pid{color:var(--ink3);font-size:11.5px;flex:none}
.empty{color:var(--ink3);font-size:12.5px;padding:14px 0}
.emptybox{grid-column:1/-1;display:flex;flex-direction:column;align-items:center;gap:10px;
  padding:64px 20px;border:1px dashed #ddd7ca;border-radius:var(--r-lg);background:#fbfaf6}
.emptybox b{font-size:14px;font-weight:600;color:var(--ink2)}
.emptybox span{font-size:12.5px;color:var(--ink3)}
.rowbtn{display:flex;gap:6px;margin:8px 0 0;flex-wrap:wrap}
#need{max-height:110px}
#outText{margin-top:8px;min-height:250px;max-height:420px;overflow:auto;resize:vertical;
  font-family:ui-monospace,Consolas,monospace;font-size:12.5px;line-height:1.7}
#toast{position:fixed;left:50%;bottom:30px;transform:translateX(-50%) translateY(12px);
  background:rgba(28,27,25,.92);color:#fff;padding:9px 18px;border-radius:9px;font-size:13px;
  opacity:0;pointer-events:none;transition:.22s;z-index:80}
#toast.on{opacity:1;transform:translateX(-50%) translateY(0)}
footer{max-width:1440px;margin:0 auto;padding:0 var(--s4) 40px;color:var(--ink3);font-size:12px;line-height:1.8}
footer .ver{margin-top:8px;font-size:11px;color:#b6b0a4;letter-spacing:.02em}
code.k{background:#efede7;padding:1px 5px;border-radius:4px;font-family:ui-monospace,Consolas,monospace;font-size:11.5px}
/* 窄屏：单列也要三块同屏 —— 保留固定高度，改为紧凑排版（隐藏说明行与示例，压矮输入框） */
@media(max-width:900px){
  body.build footer{display:none}
  #modeBuild{height:calc(100vh - 164px);min-height:0;gap:8px}
  #modeBuild .builder{grid-auto-rows:auto;grid-template-rows:auto 1fr;gap:8px}
  #modeBuild .builder > .box{height:auto;padding:10px 12px}
  #modeBuild .box > h3{font-size:12.5px;margin-bottom:4px}
  #modeBuild .box p.tip{display:none}
  #modeBuild #need{height:56px;min-height:56px;max-height:56px;margin-top:4px}
  #modeBuild .needex{display:flex;gap:5px;margin-top:5px;flex-wrap:wrap}
  #modeBuild .needex button{font-size:11px;padding:2px 7px}
  #modeBuild .needex .exlabel{display:none}
  #modeBuild .needhint{font-size:11px;margin-top:4px;min-height:14px}
  #modeBuild .optrow{margin-top:6px}
  #modeBuild #outText{flex:1 1 auto;height:auto !important;min-height:70px;max-height:none;margin-top:4px}
  #modeBuild .b-fb{flex:0 0 auto;margin-top:0}
  #modeBuild #fbText{height:46px;min-height:46px}
  #modeBuild .rowbtn{margin-bottom:2px}
}
</style>
</head>
<body>

<header>
  <div class="hwrap">
    <div class="htop">
      <h1>提示词库 · 看图选词</h1>
      <span class="sub">共 __TOTAL__ 条</span>
      <div class="tabs" role="tablist">
        <button class="tab" role="tab" aria-selected="true" data-mode="pick">① 看图选词</button>
        <button class="tab" role="tab" aria-selected="false" data-mode="build">② 按库生成</button>
      </div>
    </div>

    <div class="steps" id="stepsPick">
      <span class="step"><b>1</b>筛大类、搜关键词，或展开「筛选」按用途/质感挑</span>
      <span class="step"><b>2</b>点卡片看全文</span>
      <span class="step"><b>3</b>点「复制提示词」直接去用 <em>（卡片右上角也能复制）</em></span>
    </div>
    <div class="steps" id="stepsBuild" style="display:none">
      <span class="step"><b>1</b>写清你要的画面</span>
      <span class="step"><b>2</b>生成指令 → 复制 → 发给能读库的 AI</span>
      <span class="step"><b>3</b>不满意就写反馈 → 重写一版</span>
    </div>

    <div class="bar" id="barPick">
      <input type="search" id="q" placeholder="搜标题、正文、用途、质感…">
      <button class="fbtn" id="fToggle" aria-expanded="false">筛选：用途 / 质感 / 能力 / 模型</button>
      <span class="count" id="cnt"></span>
    </div>

    <div class="activebar" id="activebar">
      <span>已选条件：</span>
      <span id="activeList"></span>
      <button class="clearbtn" id="clearAll">清除全部筛选</button>
    </div>

    <div class="fpanel" id="fpanel"></div>
  </div>
</header>

<main>
  <div class="layout">
    <aside class="side" id="sideNav" aria-label="大类导航"></aside>
    <div class="content">
  <section id="modePick">
    <div class="grid" id="grid"></div>
  </section>

  <section id="modeBuild" style="display:none">
    <div class="builder">
      <div class="box">
        <h3><b>1</b>你的需求</h3>
        <p class="tip">写一句就行；要什么风格、什么场景、给谁用，越具体越好。</p>
        <textarea id="need" placeholder="例如：一位蓝发少女站在雨夜便利店门口，霓虹反光，想要日式 3D CG 静帧质感"></textarea>
        <div class="needex" id="needEx">
          <span class="exlabel">试试</span>
          <button type="button" data-ex="少女在窗边看书，午后斜光，真实感">窗边看书·午后斜光</button>
          <button type="button" data-ex="雨夜街头，霓虹反光，湿地面倒影">雨夜街头·霓虹</button>
          <button type="button" data-ex="古风少女撑着油纸伞走过庭院，黄昏侧光">古风庭院·撑伞</button>
          <button type="button" data-ex="少女站在海边护栏旁，逆风回眸">海边护栏·逆风</button>
          <button type="button" data-ex="产品白底图，棚拍柔光，干净背景">白底商品图</button>
        </div>
        <p class="needhint" id="needHint"></p>
        <div class="optrow">
          <span class="optlabel">画幅</span>
          <button type="button" class="aspectbtn" id="aspectBtn" aria-expanded="false" aria-haspopup="true">
            <span class="mini" id="aspectMini"></span>
            <span id="aspectText">9:16</span>
          </button>
          <div class="aspectpop" id="aspectPop"></div>
          <span class="optlabel" style="margin-left:12px">模型</span>
          <select id="modelSel" class="modelsel">
            <option value="">自动判断</option>
            <option value="mj">Midjourney</option>
            <option value="nai">NovelAI</option>
            <option value="sd">Stable Diffusion</option>
            <option value="gpt">GPT 图像</option>
            <option value="generic">通用</option>
          </select>
          <input id="exclude" type="text" class="exinput" placeholder="排除（可选）：挂绳、包边、亚克力反光…">
        </div>
      </div>

      <div class="box">
        <h3><b>2</b>生成指令</h3>
        <p class="tip">这段是给 AI 的施工说明：让它自己去库里找参照，再写提示词。</p>
        <div class="rowbtn">
          <button class="act primary" id="btnGen">生成指令</button>
          <button class="act" id="btnCopyOut">复制</button>
          <button class="act" id="btnClear">清空</button>
        </div>
        <textarea id="outText" readonly placeholder="写好需求后点「生成指令」，这段直接粘给能读文件的 AI"></textarea>
        <p class="stale" id="outStale"></p>
      </div>
    </div>

    <div class="box b-fb" id="fbBox">
      <div class="fbhead">
        <h3><b>3</b>不满意？说说哪里不对</h3>
        <span class="tip">带上这些意见重写一版，其余保持</span>
      </div>
      <div class="fbrow">
        <textarea id="fbText" placeholder="例如：脸太假像塑料、没有夜雨的感觉、构图太满、光太亮…"></textarea>
        <button class="act primary" id="btnRegen">按反馈重写</button>
      </div>
    </div>
  </section>
    </div>
  </div>
</main>

<footer>
  <p>配图约定：把图片放进库根目录的 <code class="k">images/</code>，文件名用<strong>条目编号</strong>，例如 <code class="k">images/midjourney-31.jpg</code>（支持 jpg / png / webp / jpeg）。没图显示占位，不影响选词与复制。</p>
  <p>本页由 <code class="k">build_gallery.py</code> 从 <code class="k">PROMPT_MASTER.md</code> 与 <code class="k">capabilities.json</code> 生成，条目有变请重跑脚本。</p>
  <p class="ver">v2026.11.30 · 153 条 · 8 大类 · 单文件离线可用 · 五套自检通过</p>
</footer>

<div class="overlay" id="ov"></div>
<aside class="panel" id="panel">
  <div class="phead">
    <div>
      <h2 id="pTitle"></h2>
      <div class="pmeta" id="pMeta"></div>
    </div>
    <button class="close" id="btnClose" aria-label="关闭">×</button>
  </div>
  <div class="pbody">
    <ul class="metalist" id="pMetaList"></ul>
    <pre id="pPrompt"></pre>
  </div>
  <div class="pfoot">
    <button class="act primary" id="btnCopy">复制提示词</button>
    <span class="hint" id="pTip"></span>
  </div>
</aside>

<div id="toast"></div>

<script id="DATA" type="application/json">__DATA__</script>
<script>
(function(){
  var DATA = JSON.parse(document.getElementById('DATA').textContent);
  var BY_ID = {}; DATA.forEach(function(e){ BY_ID[e.id] = e; });
  var EXT = ['jpg','png','webp','jpeg'];
  var DIMS = [{key:'use',label:'用途'},{key:'tex',label:'质感'},{key:'cap',label:'能力'},{key:'model',label:'模型'}];
  var CATS = [];
  DATA.forEach(function(e){ if(e.cat && CATS.indexOf(e.cat)<0) CATS.push(e.cat); });

  var CAT_COLOR = {
    '人物':'#a06a3c','场景':'#4d6b6f','构图':'#6b5b7e','周边':'#5f7350',
    '特效':'#a3553f','艺术':'#8c5d6b','工具':'#5e5b55'
  };
  var state = { q:'', cat:'', use:[], tex:[], cap:[], model:[], aspect:'9:16' };

  // 搜索命中高亮：先转义再加 <mark>，避免把用户输入当 HTML
  function hl(s){
    var out = esc(s || '');
    if(!state.q) return out;
    try{
      var q = state.q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      return out.replace(new RegExp('(' + q + ')', 'ig'), '<mark>$1</mark>');
    }catch(e){ return out; }
  }
  // 搜索命中在正文时，摘要临时换成命中片段，让人知道为什么这张卡出来了
  function snippetOf(e){
    var brief = e.brief || '';
    if(!state.q) return brief;
    var q = state.q.toLowerCase();
    if(brief.toLowerCase().indexOf(q) >= 0) return brief;
    var p = (e.prompt || '').replace(/\s+/g, ' ');
    var at = p.toLowerCase().indexOf(q);
    if(at < 0) return brief;
    var frag = p.slice(Math.max(0, at - 14), at + 40)
      .replace(/[|`#>]/g, ' ').replace(/\s+/g, ' ').trim();
    return '…' + frag + '…';
  }
  function esc(s){ return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
  function imgUrl(id,i){ return 'images/' + id + '.' + EXT[i||0]; }

  var toastEl = document.getElementById('toast');
  function toast(msg){
    toastEl.textContent = msg; toastEl.classList.add('on');
    clearTimeout(toastEl._h); toastEl._h = setTimeout(function(){ toastEl.classList.remove('on'); }, 1500);
  }

  document.addEventListener('error', function(ev){
    var img = ev.target;
    if(!img || img.tagName !== 'IMG' || !img.dataset.id) return;
    var n = parseInt(img.dataset.step || '0', 10) + 1;
    img.dataset.step = n;
    if(n < EXT.length){ img.src = imgUrl(img.dataset.id, n); }
    else { img.style.display='none'; var ph = img.parentNode.querySelector('.ph'); if(ph) ph.style.display='flex'; }
  }, true);

  // 干净取样：丢掉文档级前言（说明/来源/使用说明…）、内部 # 小标题，优先取「提示词：」后的正文
  function sampleOf(e){
    var lines = (e.prompt||'').split('\n').map(function(s){ return s.trim(); }).filter(Boolean);
    var out = [], skip = /^(说明|来源|使用说明|注|注意|⚠|—{2,}|-{2,})/;
    for(var i=0;i<lines.length;i++){
      var L = lines[i]
        .replace(/\*\*/g,'')                       // 去加粗
        .replace(/^\s*[-*•·]\s+/,'')               // 去行首项目符号（列表式条目常这样写）
        .replace(/^\s*\d+[.、)]\s+/,'')            // 去「1. 2. 」式编号
        .replace(/^[*`\s]+|[*`\s]+$/g,'')
        .trim();
      if(!L) continue;
      if(L.indexOf('【中文对照】') === 0) break;   // 到译文就停，中文不再进样例
      if(/^【[^】]{1,8}】$/.test(L)) continue;      // 纯标签行，如【提示词原文】
      L = L.replace(/^【[^】]{1,10}】\s*/, '');      // 标签与正文同行时只剥标记
      if(L.charAt(0) === '>') continue;            // 引用块（元信息残留）
      if(out.length && /^风格关键词[：:]/.test(L)) break;  // 多变体条目：只取第一个变体
      if(/^#{1,6}\s/.test(L)) continue;           // 内部小标题
      if(skip.test(L)) continue;
      // 文档尾巴（调用建议、直接复制使用之类）不是提示词本体
      if(/^(调用建议|使用建议|用法|备注|以上|原文|直接整段|直接复制|复制即可|可与|可配合|配合|建议与)/.test(L)) continue;
      L = L.replace(/^(风格关键词|风格词|提示词|正面)[：:]\s*/, '');   // 条目内的小标签
      var m = L.match(/^提示词[：:]\s*(.+)$/);
      out.push(m ? m[1] : L);
      if(out.join(' ').length >= 300) break;
    }
    var s = out.join(' ').replace(/\s+/g,' ').trim();
    s = s.replace(/^(正向|正面)[：:]\s*/,'');                       // 去掉「正向：」标签
    s = s.split(/(?:负面[：:]|Negative prompt|Undesired content)/i)[0]; // 负面段不属于正面样例
    s = s.trim();
    if(s.length > 260){
      s = s.slice(0, 260);
      var cut = Math.max(s.lastIndexOf('。'), s.lastIndexOf('．'), s.lastIndexOf('. '), s.lastIndexOf('；'), s.lastIndexOf('，'));
      if(cut > 120){
        s = s.slice(0, cut + 1).replace(/[，、；,;]\s*$/, '') + '…';   // 断在完整处，去掉尾巴标点
      }
    }
    return s;
  }

  // 结构轴：先按分句/短语切分，再给每个片段归一个维度，最后按片段顺序还原"信息顺序"。
  // 直接拿全文搜关键词位置，遇到英文长句（MJ 条目）或列表式条目会失准——语序和字符位置不是一回事。
  var AXES = [
    ['面部', /面部|五官|脸型|眼睛|眼神|表情|嘴唇|皮肤|face|eyes|expression|skin|lips/i],
    ['发型', /发型|头发|发丝|马尾|丸子头|hair|ponytail|bangs/i],
    ['服装', /服装|穿着|衣|裙|外套|制服|旗袍|wearing|dress|outfit|uniform|shirt|jacket/i],
    ['道具', /道具|手持|拿着|捧着|持剑|props?|holding|sword|umbrella/i],
    ['姿态', /站姿|坐姿|侧卧|倚|跪|回眸|侧身|仰头|\bstanding\b|\bsitting\b|\blying\b|\bkneeling\b|\bposes?\b|\bturning\b/i],
    ['光线', /光线|打光|布光|逆光|侧光|照明|lighting|backlight|rim light|hard light|soft light/i],
    ['镜头', /镜头|焦距|光圈|景深|机位|lens|aperture|depth of field|bokeh|\d+mm/i],
    ['构图', /构图|取景|裁切|景别|特写|近景|全身|半身|构图|composition|framing|crop|close-up|full body|portrait shot/i],
    ['色彩', /色彩|色调|配色|调色|color|palette|grading|tone/i],
    ['质感', /质感|材质|纹理|颗粒|texture|material|grain/i],
    ['氛围', /氛围|情绪|感觉|气质|mood|atmosphere|vibe/i],
    ['主体', /主体|人物|一位|一个|少女|女性|男生|男孩|女子|男子|博主|模特|角色|主角|subject|woman|man|girl|boy|1girl|solo|character|warrior|knight|figure/i]
  ];
  function axisOfSeg(seg){
    for(var i=0;i<AXES.length;i++){ if(AXES[i][1].test(seg)) return AXES[i][0]; }
    return '';
  }
  function segsOf(e){
    var txt = (e.prompt || '').split('\n').map(function(l){
      var x = l.trim();
      if(!x || x.charAt(0) === '>' || /^#{1,6}\s/.test(x)) return '';
      return x.replace(/^【[^】]{1,10}】\s*/, '');   // 【主体】这类小标题和内容同行，只剥标记，别整行丢
    }).filter(Boolean).join('\n');
    txt = txt.split(/(?:负面[：:]|Negative prompt|Undesired content)/i)[0];   // 负面段不参与结构
    return txt.split(/[,，。；;！!？?\n]+/).map(function(s){ return s.trim(); }).filter(Boolean);
  }
  function axesOf(e){
    var segs = segsOf(e);
    var names = [];
    for(var i=0;i<segs.length && i<80;i++){
      var a = axisOfSeg(segs[i]);
      if(a && names.indexOf(a) < 0) names.push(a);
    }
    return names;
  }

  // 参考条目自带的参数（--ar / --stylize / --profile …），用于提示"这条是怎么收尾的"
  function paramsOf(e){
    var all = [], re = /--[a-z]+(?:\s+[0-9:.]+)?/g, m;
    while((m = re.exec(e.prompt || ''))) all.push(m[0].trim());
    // 去重并让 --ar 排在最前（它决定画幅，最容易被下游漏掉）
    var uniq = [];
    all.forEach(function(x){ if(uniq.indexOf(x) < 0) uniq.push(x); });
    uniq.sort(function(x,y){ return (y.indexOf('--ar')===0) - (x.indexOf('--ar')===0); });
    return uniq.slice(0, 3);
  }

  function modelOf(list){
    var has = { Midjourney:false, NovelAI:false, SD:false, GPT:false };
    list.forEach(function(e){
      (e.tags.model || []).forEach(function(m){ if(m in has) has[m] = true; });
    });
    if(has.Midjourney && has.NovelAI) return 'mixed';
    if(has.Midjourney) return 'mj';
    if(has.NovelAI) return 'nai';
    if(has.SD) return 'sd';
    if(has.GPT) return 'gpt';
    return 'generic';
  }

  var ASPECTS = [['1:1',1,1],['3:4',3,4],['2:3',2,3],['4:5',4,5],['9:16',9,16],
                 ['3:2',3,2],['4:3',4,3],['16:9',16,9],['21:9',21,9]];
  var AR_LABEL = {'1:1':'方图 1:1','3:4':'竖版 3:4','2:3':'竖版 2:3','4:5':'竖版 4:5',
                  '9:16':'竖版 9:16','3:2':'横版 3:2','4:3':'横版 4:3','16:9':'横版 16:9','21:9':'超宽 21:9'};
  var NAI_RES = {'1:1':'1024×1024','3:4':'896×1152','2:3':'832×1216','4:5':'896×1088',
                 '9:16':'832×1216','3:2':'1216×832','4:3':'1152×896','16:9':'1216×832','21:9':'1536×640'};

  // 写法类型：决定下游该写 tag 串还是写叙述句，比"结构顺序"更前置
  function styleOf(e){
    // 先剔掉结构标签行与内部小标题，否则【提示词原文】会被误判成「结构化分段」
    var s = (e.prompt || '').split('\n').map(function(l){
      var x = l.trim();
      if(!x || /^#{1,6}\s/.test(x) || x.charAt(0) === '>') return '';
      return x.replace(/^【[^】]{1,10}】\s*/, '');
    }).filter(Boolean).join('\n');

    if(/--profile|--sref/.test(s) && s.split('\n').filter(function(l){ return l.indexOf('|') > 0; }).length >= 3)
      return '参数码表（码值 + 名称）';
    if(/【[^】]{1,10}】/.test(s)) return '结构化分段（小标题分节）';

    // 列表式条目：过半行以项目符号/编号开头
    var allLines = s.split('\n').filter(function(x){ return x.trim(); });
    var bullets = allLines.filter(function(x){ return /^\s*([-*•·]|\d+[.、)])\s+/.test(x); }).length;
    if(allLines.length >= 4 && bullets / allLines.length >= 0.6) return '条目式清单（逐行一条特征）';

    var parts = s.split(/[,，]/).filter(function(x){ return x.trim(); });
    var avg = parts.length ? s.length / parts.length : 0;
    var periods = (s.match(/。/g) || []).length;   // 中文句号多 = 叙述句，不是 tag 串
    if(periods >= 2) return '长句叙述（整段自然语言）';
    if(parts.length >= 14 && avg < 24) return 'tag 串（逗号分隔短词）';
    if(parts.length >= 10 && avg < 70) return '短语串（逗号分隔的描写块）';
    if(parts.length <= 8 && s.length > 120) return '长句叙述（整段自然语言）';
    return '混合写法';
  }

  // 不适合当"骨架"的条目：风格码合集、待补充
  function isSkeletonBad(e){
    return /风格码|待补充/.test(e.title);
  }

  function hasTag(e,key,t){ return (e.tags[key]||[]).indexOf(t) >= 0; }
  function match(e){
    if(state.cat && e.cat !== state.cat) return false;
    for(var i=0;i<DIMS.length;i++){
      var k = DIMS[i].key, sel = state[k];
      if(sel.length && !sel.some(function(t){ return hasTag(e,k,t); })) return false;
    }
    if(state.q){
      var q = state.q.toLowerCase();
      var hay = [e.id,e.title,e.display_title,e.cat,e.prompt,e.brief,
        (e.tags.use||[]).join(' '),(e.tags.tex||[]).join(' '),
        (e.tags.cap||[]).join(' '),(e.tags.model||[]).join(' ')].join(' ').toLowerCase();
      if(hay.indexOf(q) < 0) return false;
    }
    return true;
  }

  function catChipsHTML(active){
    var h = '<button class="chip" data-cat="" aria-pressed="'+(active==='')+'">全部<i>'+DATA.length+'</i></button>';
    CATS.forEach(function(c){
      var n = DATA.filter(function(e){return e.cat===c;}).length;
      h += '<button class="chip" data-cat="'+c+'" aria-pressed="'+(active===c)+'">'+c+'<i>'+n+'</i></button>';
    });
    return h;
  }
  var _cc = document.getElementById('catChips'); if(_cc) _cc.innerHTML = catChipsHTML('');

  function buildFilterPanel(){
    var html = '';
    DIMS.forEach(function(d){
      var cnt = {};
      DATA.forEach(function(e){ (e.tags[d.key]||[]).forEach(function(t){ cnt[t]=(cnt[t]||0)+1; }); });
      var tags = Object.keys(cnt).sort(function(a,b){ return cnt[b]-cnt[a] || a.localeCompare(b,'zh'); });
      if(!tags.length) return;
      html += '<div class="fgroup"><span class="flabel">'+d.label+'</span><div class="chips">';
      tags.forEach(function(t){
        var on = state[d.key].indexOf(t) >= 0;
        html += '<button class="chip" data-dim="'+d.key+'" data-tag="'+esc(t)+'" aria-pressed="'+on+'">'
              + esc(t) + '<i>'+cnt[t]+'</i></button>';
      });
      html += '</div></div>';
    });
    document.getElementById('fpanel').innerHTML = html;
  }
  buildFilterPanel();

  document.getElementById('fpanel').addEventListener('click', function(ev){
    var b = ev.target.closest('.chip'); if(!b) return;
    var k = b.dataset.dim, t = b.dataset.tag, arr = state[k];
    var i = arr.indexOf(t);
    if(i >= 0) arr.splice(i,1); else arr.push(t);
    b.setAttribute('aria-pressed', String(arr.indexOf(t)>=0));
    render(); renderSide(); renderActive(); renderAspect(); renderNeedHint();
  document.getElementById('need').addEventListener('input', renderNeedHint);
  });

  document.getElementById('fToggle').onclick = function(){
    var on = this.getAttribute('aria-expanded') === 'true';
    this.setAttribute('aria-expanded', String(!on));
    document.getElementById('fpanel').classList.toggle('on', !on);
  };

  function renderActive(){
    var box = document.getElementById('activebar'), list = document.getElementById('activeList');
    var parts = [];
    if(state.cat) parts.push('大类：'+state.cat);
    DIMS.forEach(function(d){ if(state[d.key].length) parts.push(d.label+'：'+state[d.key].join(' / ')); });
    if(state.q) parts.push('搜索：'+state.q);
    box.classList.toggle('on', parts.length > 0);
    box.style.display = (parts.length && document.getElementById('modePick').style.display !== 'none') ? 'flex' : 'none';
    list.textContent = parts.join('；');
  }

  document.getElementById('clearAll').onclick = function(){
    state.cat=''; state.q=''; state.use=[]; state.tex=[]; state.cap=[]; state.model=[];
    document.getElementById('q').value='';
    var _c2 = document.querySelectorAll('#catChips .chip'); if(_c2.length) _c2.forEach(function(c){ c.setAttribute('aria-pressed', String(c.dataset.cat==='')); });
    buildFilterPanel(); renderSide(); render(); renderActive(); toast('已清除全部筛选');
  };

  /* ---------- 画幅九宫格 ---------- */
  function miniBox(w, h, big){
    var max = big ? 26 : 14, m = max / Math.max(w, h);
    return '<span class="mini" style="width:' + Math.round(w*m) + 'px;height:' + Math.round(h*m) + 'px"></span>';
  }
  function renderAspect(){
    var pop = document.getElementById('aspectPop');
    pop.innerHTML = ASPECTS.map(function(a){
      var on = a[0] === state.aspect;
      return '<button type="button" class="aspectopt" data-ar="' + a[0] + '" role="option" aria-selected="' + on + '">'
           + miniBox(a[1], a[2], true) + '<span class="lbl">' + a[0] + '</span></button>';
    }).join('');
    var cur = ASPECTS.filter(function(a){ return a[0] === state.aspect; })[0] || ASPECTS[4];
    document.getElementById('aspectText').textContent = cur[0];
    document.getElementById('aspectMini').outerHTML = miniBox(cur[1], cur[2], false).replace('class="mini"', 'class="mini" id="aspectMini"');
  }
  document.getElementById('aspectBtn').onclick = function(ev){
    ev.stopPropagation();
    var pop = document.getElementById('aspectPop');
    var on = pop.classList.toggle('on');
    this.setAttribute('aria-expanded', String(on));
  };
  document.getElementById('aspectPop').onclick = function(ev){
    var b = ev.target.closest('.aspectopt'); if(!b) return;
    state.aspect = b.dataset.ar;
    renderAspect();
    document.getElementById('aspectPop').classList.remove('on');
    document.getElementById('aspectBtn').setAttribute('aria-expanded','false');
    var _o = document.getElementById('outText'), _s = document.getElementById('outStale');
    if(_o && _s) _s.textContent = _o.value ? '画幅已改为 ' + state.aspect + '，上面的指令还是旧的，点「生成指令」更新' : '';
    toast('画幅已设为 ' + state.aspect);
  };
  document.addEventListener('click', function(ev){
    if(!ev.target.closest('.optrow') && !ev.target.closest('#aspectPop')){
      document.getElementById('aspectPop').classList.remove('on');
      document.getElementById('aspectBtn').setAttribute('aria-expanded','false');
    }
  });

  /* ---------- 左侧大类导航（P3） ---------- */
  function renderSide(){
    var box = document.getElementById('sideNav');
    var total = DATA.length;
    var h = '<button class="snav" data-cat="" aria-current="' + (state.cat===''?'true':'false') + '" style="--dot:#8a6a3b">'
          + '<span class="dot"></span><span class="nm">全部</span><span class="num">' + total + '</span></button>';
    CATS.forEach(function(c){
      var n = DATA.filter(function(e){ return e.cat === c; }).length;
      h += '<button class="snav" data-cat="' + c + '" aria-current="' + (state.cat===c?'true':'false')
         + '" style="--dot:' + (CAT_COLOR[c] || '#8a6a3b') + '">'
         + '<span class="dot"></span><span class="nm">' + c + '</span><span class="num">' + n + '</span></button>';
    });
    box.innerHTML = h;
  }
  document.getElementById('sideNav').addEventListener('click', function(ev){
    var b = ev.target.closest('.snav'); if(!b) return;
    state.cat = b.dataset.cat;
    renderSide(); render(); renderActive();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  var grid = document.getElementById('grid');
  function render(){
    var list = DATA.filter(match);
    document.getElementById('cnt').textContent = '显示 ' + list.length + ' / ' + DATA.length;
    var html = '';
    list.forEach(function(e, i){
      var pair = [];
      (e.tags.use||[]).forEach(function(t){ pair.push({k:'use', t:t}); });
      (e.tags.tex||[]).forEach(function(t){ pair.push({k:'tex', t:t}); });
      var tg = pair.slice(0,3).map(function(o){
        return '<i data-dim="'+o.k+'" data-tag="'+esc(o.t)+'">'+esc(o.t)+'</i>';
      }).join('');
      var col = CAT_COLOR[e.cat] || '#8a6a3b';
      html += '<article class="card" data-id="'+e.id+'" tabindex="0" style="border-left-color:'+col+';animation-delay:'+Math.min(i*12,220)+'ms">'
        + '<div class="thumb">'
        +   '<img alt="" loading="lazy" data-id="'+e.id+'" src="'+imgUrl(e.id)+'"'
        +     ' onerror="this.remove()" onload="this.style.opacity=1">'
        +   '<div class="ph"><span>暂无配图 · 按编号命名即可显示</span></div>'
        +   '<span class="tid">'+e.id+'</span>'
        +   (state.cat ? '' : '<span class="badge" style="--bcol:'+col+'">'+e.cat+'</span>')
        +   '<button class="copybtn" data-copy="'+e.id+'">复制</button>'
        + '</div>'
        + '<div class="cbody">'
        +   '<div class="ctitle">'+hl(e.display_title||e.title)+'</div>'
        +   '<div class="cbrief">'+hl(snippetOf(e))+'</div>'
        +   '<div class="tg">'+tg+'</div>'
        + '</div></article>';
    });
    grid.innerHTML = html || '<div class="emptybox"><b>没有匹配的条目</b>'
      + '<span>换个关键词，或放宽筛选条件</span>'
      + '<button class="act" id="btnEmptyClear">清除全部筛选</button></div>';
    var be = document.getElementById('btnEmptyClear');
    if(be) be.onclick = function(){ document.getElementById('clearAll').click(); };
  }

  grid.addEventListener('click', function(ev){
    var tag = ev.target.closest('.tg i');
    if(tag){
      ev.stopPropagation();
      var k = tag.dataset.dim, t = tag.dataset.tag, arr = state[k];
      if(arr.indexOf(t) < 0) arr.push(t);
      buildFilterPanel(); render(); renderActive();
      document.getElementById('fToggle').setAttribute('aria-expanded','true');
      document.getElementById('fpanel').classList.add('on');
      toast('已按「'+t+'」筛选');
      return;
    }
    var cp = ev.target.closest('.copybtn');
    if(cp){ ev.stopPropagation(); copy(BY_ID[cp.dataset.copy].prompt); return; }
    var card = ev.target.closest('.card');
    if(card) openDetail(card.dataset.id);
  });
  grid.addEventListener('keydown', function(ev){
    var card = ev.target.closest('.card');
    if(card && (ev.key==='Enter'||ev.key===' ')){ ev.preventDefault(); openDetail(card.dataset.id); }
  });

  var panel = document.getElementById('panel'), ov = document.getElementById('ov'), current = null;
  function openDetail(id){
    var e = BY_ID[id]; if(!e) return;
    current = e;
    document.getElementById('pTitle').textContent = e.title;
    document.getElementById('pMeta').innerHTML =
      '<span class="pidmono">' + e.id + '</span><span class="catpill">' + e.cat + '</span>';
    var ml = document.getElementById('pMetaList');
    ml.innerHTML = e.meta.length
      ? e.meta.map(function(m){
          var i = m.indexOf('：');
          return i>0 ? '<li><b>'+esc(m.slice(0,i))+'</b>：'+esc(m.slice(i+1))+'</li>' : '<li>'+esc(m)+'</li>';
        }).join('')
      : '<li class="meta-empty">本条无元信息，正文见下</li>';
    document.getElementById('pPrompt').textContent = e.prompt;
    document.getElementById('panel').style.setProperty('--panel-accent', CAT_COLOR[e.cat] || '#8a6a3b');
    document.getElementById('pTip').textContent = '';
    panel.classList.add('on'); ov.classList.add('on');
  }
  function closeDetail(){ panel.classList.remove('on'); ov.classList.remove('on'); current=null; }
  document.getElementById('btnClose').onclick = closeDetail;

  function copy(text){
    if(!text) return;
    var done = function(){ toast('已复制，可直接粘贴使用'); };
    if(navigator.clipboard && window.isSecureContext){
      navigator.clipboard.writeText(text).then(done, fallback);
    } else { fallback(); }
    function fallback(){
      var ta = document.createElement('textarea');
      ta.value = text; ta.style.position='fixed'; ta.style.opacity='0';
      document.body.appendChild(ta); ta.select();
      try{ document.execCommand('copy'); done(); }catch(e){ toast('复制失败，请手动选中'); }
      document.body.removeChild(ta);
    }
  }
  document.getElementById('btnCopy').onclick = function(){ if(current) copy(current.prompt); };

  function setMode(m){
    document.querySelectorAll('.tab').forEach(function(x){ x.setAttribute('aria-selected', String(x.dataset.mode===m)); });
    document.getElementById('modePick').style.display = (m==='pick')?'':'none';
    document.getElementById('modeBuild').style.display = (m==='build')?'':'none';
    document.getElementById('barPick').style.display = (m==='pick')?'':'none';
    document.getElementById('stepsPick').style.display = (m==='pick')?'':'none';
    document.getElementById('stepsBuild').style.display = (m==='build')?'':'none';
    document.body.classList.toggle('build', m === 'build');
    document.getElementById('fToggle').style.display = (m==='pick')?'':'none';
    var fp = document.getElementById('fpanel');
    if(m!=='pick'){ fp.classList.remove('on'); }
    var ab = document.getElementById('activebar');
    ab.classList.remove('on'); renderActive();
    document.querySelector('.layout').classList.toggle('no-side', m === 'build');

    if(location.hash !== '#'+m) history.replaceState(null,'','#'+m);
  }
  document.querySelectorAll('.tab').forEach(function(t){
    t.onclick = function(){ setMode(t.dataset.mode); };
  });

  var _lastY = 0;
  window.addEventListener('scroll', function(){
    var y = window.scrollY || document.documentElement.scrollTop;
    var hide = y > 70;
    ['stepsPick','stepsBuild'].forEach(function(id){
      var el = document.getElementById(id);
      if(el && el.offsetParent !== null) el.classList.toggle('hide', hide);
    });
    _lastY = y;
  }, { passive: true });

  function renderNeedHint(){
    var el = document.getElementById('needHint');
    if(!el) return;
    var v = document.getElementById('need').value;
    var gaps = gapsOf(v);
    if(!v.trim()){
      el.className = 'needhint';
      el.textContent = '';
      return;
    }
    if(!gaps.length){
      el.className = 'needhint ok';
      el.textContent = '需求已经够具体了，直接生成即可。';
      return;
    }
    var canFill = 0;
    el.className = 'needhint';
    var _o = document.getElementById('outText'), _s = document.getElementById('outStale');
    if(_o && _s && _o.value) _s.textContent = '需求已改，点「生成指令」更新';
    el.innerHTML = '还缺 <b>' + gaps.join('、') + '</b>'
      + (canFill ? '（已选参考里能补上 ' + canFill + ' 项）' : (refs.length ? '' : '（勾参考条目可自动补）'));
  }

  var q = document.getElementById('q');
  // 需求示例：一点即填
  var _needEx = document.getElementById('needEx');
  if(_needEx){
    _needEx.addEventListener('click', function(ev){
      var b = ev.target.closest('button[data-ex]');
      if(!b) return;
      var nd = document.getElementById('need');
      nd.value = b.dataset.ex;
      nd.dispatchEvent(new Event('input', { bubbles: true }));
      nd.focus();
    });
  }

  var _qTimer = null;
  q.addEventListener('input', function(){
    clearTimeout(_qTimer);
    _qTimer = setTimeout(function(){ state.q = q.value.trim(); render(); renderActive(); }, 110);
  });

  var _ccEl = document.getElementById('catChips');
  if(_ccEl) _ccEl.addEventListener('click', function(ev){
    var b = ev.target.closest('.chip'); if(!b) return;
    state.cat = b.dataset.cat;
    document.querySelectorAll('#catChips .chip').forEach(function(c){
      c.setAttribute('aria-pressed', String(c.dataset.cat===state.cat));
    });
    renderSide(); render(); renderActive();
  });

  var picked = [];

  // 需求里若直接点名模型，以它为准（"以 mj 为主"这类表述很常见）
  function modelFromNeed(need){
    var s = (need || '').toLowerCase();
    if(/\bmidjourney\b|\bmj\b|mid\s*journey/.test(s)) return 'mj';
    if(/\bnovelai\b|\bnai\b/.test(s)) return 'nai';
    if(/stable\s*diffusion|\billustrious\b|\bsd\b/.test(s)) return 'sd';
    if(/\bgpt\b|chatgpt/.test(s)) return 'gpt';
    return '';
  }

  // 每条参考"在拍什么"的语义说明——只给结构顺序和截断样例，模型只会模仿句式，
  // 不知道这条为什么这样写。这里用元信息 + 摘要拼一句语义。
  function semanticOf(e){
    var bits = [];
    if(e.tags.use && e.tags.use.length) bits.push('用途：' + e.tags.use.join('、'));
    if(e.tags.tex && e.tags.tex.length) bits.push('质感：' + e.tags.tex.join('、'));
    var p = (e.prompt || '').split('\n').map(function(l){
        return l.replace(/\*\*/g, '').replace(/^[-*_=\s]{2,}/, '').trim();
      })
      .filter(function(l){
        return l && !/^#/.test(l) && l.charAt(0) !== '>' &&
               !/^(说明|来源|用途|使用|注|⚠)/.test(l);
      }).join(' ');
    var first = (p.split(/[。]/)[0] || '')
      .replace(/(风格关键词|风格词|提示词|正面|正向)[：:]/g, ' ')
      .replace(/\s+/g, ' ').trim();
    if(first && (e.tags.use || []).join('、').indexOf(first) < 0) bits.push('起笔：' + first.slice(0, 56));
    return bits.join('｜');
  }

  // 画幅方向不同时，给出具体的构图改法，而不是只说"别照抄"
  function arAdvice(from, to){
    function orient(a){ var p = String(a).split(':'); return (p[0] / p[1]) > 1 ? 'wide' : 'tall'; }
    if(orient(from) === orient(to)) return '';
    return orient(to) === 'tall'
      ? '参考是横向构图，目标改竖：主体居中、上下补环境，别把横构图压窄'
      : '参考是竖向构图，目标改横：主体放三分线一侧，左右补环境与留白，别把竖构图塞进宽幅';
  }

  // 从参考条目里捞负面词，给 SD / NAI 一个可用的起点
  function negOf(e){
    var p = e.prompt || '';
    var m = p.match(/(?:negative prompt|undesired content)\s*[:：]\s*([\s\S]{0,500})/i);
    if(!m) return [];
    return m[1].split(/[,，\n]+/)
      .map(function(s){ return s.replace(/^[-*\s]+/, '').trim(); })
      .filter(function(s){ return s && s.length < 40; })
      .slice(0, 10);
  }

  // 需求缺哪些维度：只做提示，不拦人。缺的用参考条目补。
  var NEED_DIMS = [
    ['主体', /少女|少年|女孩|男孩|女性|男性|人像|人物|角色|模特|博主|男人|女人|猫|狗|产品|商品|建筑|风景|城市|woman|man|girl|boy|character|figure|product/i],
    ['场景', /窗边|街|林|室内|室外|房间|卧室|客厅|海边|沙滩|雨中|雨夜|便利店|咖啡|教室|山|湖|城市|庭院|废土|沙漠|雪原|阳台|天台|森林|白底|棚拍|影棚|纯色背景|平铺|背景板|forest|street|room|beach|alley|city|indoor|outdoor|background/i],
    ['动作', /站|坐|躺|跪|走|跑|回眸|看书|抽烟|举|抱|倚|低头|抬头|转身|撑伞|侧身|侧行|手持|手握|托住|拿着|standing|sitting|lying|turning|looking|holding|walking/i],
    ['光线', /光|晨|午|黄昏|傍晚|夜|逆光|侧光|柔光|霓虹|灯|light|lighting|sunset|golden hour|backlight|neon/i],
    ['色彩', /色调|配色|冷调|暖调|黑白调|青橙调|莫兰迪|color\s*(palette|grading|tone)|desaturated\s*tones?|muted\s*(color|tone)/i]
  ];
  // 「主体」不参与自动补齐：从参考里抄一句英文人物描述，会把成片直接带成参考里的人
  function gapsOf(need){
    var s = need || '';
    var noSub = noSubject(s);
    var skip = function(name){ return name === '主体' || (noSub && name === '动作'); };
    if(!s.trim()) return NEED_DIMS.map(function(d){ return d[0]; }).filter(function(x){ return !skip(x); });
    return NEED_DIMS.filter(function(d){ return !skip(d[0]) && !d[1].test(s); })
                    .map(function(d){ return d[0]; });
  }
  function noSubject(need){
    return !/少女|少年|女孩|男孩|女性|男性|人物|角色|模特|博主|男人|女人|主体|woman|man|girl|boy|character/i.test(need || '');
  }

  // 从参考条目里取某维度的代表短语，用来补空缺。
  // 注意：不能复用结构轴的判定——同一分句常常同时含"动作+场景"，
  // 结构轴只会归给第一个命中的维度，场景就被吞掉了。这里按维度自己的关键词找。
  function pickFill(refs, dim, used){
    var d = null;
    for(var i = 0; i < NEED_DIMS.length; i++){ if(NEED_DIMS[i][0] === dim){ d = NEED_DIMS[i]; break; } }
    if(!d) return null;
    used = used || {};

    var cands = [];
    for(var r = 0; r < refs.length; r++){
      // 标题先看：像「海边栏杆·逆风回眸」「竹林小径·撑伞侧行」这类要素，
      // 正文往往写成英文描写块，只有标题里有中文短词。
      var tsegs = String(refs[r].title || '')
        .replace(/（[^）]*）/g, '')
        .split(/[·｜|、/，,\s]+/)
        .map(function(x){ return x.trim(); })
        .filter(function(x){ return x.length >= 2 && x.length <= 14; });
      for(var ti = 0; ti < tsegs.length; ti++){
        if(!d[1].test(tsegs[ti])) continue;
        if(used[tsegs[ti]]) continue;
        cands.push({ text: tsegs[ti], from: refs[r].id, len: tsegs[ti].length, fromTitle: true });
      }
      var segs = segsOf(refs[r]);
      for(var k = 0; k < segs.length; k++){
        var s = segs[k];
        if(s.length < 2 || !d[1].test(s)) continue;
        if(s.length > 44){
          // 英文长句：先取句首一段（通常信息最密），按词边界收尾；
          // 命中词不在句首时才取命中词附近的窗口，且两端都对齐到空格。
          var cand = s.slice(0, 46);
          var sp = cand.lastIndexOf(' ');
          if(sp > 18) cand = cand.slice(0, sp);
          if(!d[1].test(cand)){
            var at = s.search(d[1]);
            var from = Math.max(0, at - 24);
            var sp0 = s.indexOf(' ', from);
            if(sp0 > 0 && sp0 < at) from = sp0 + 1;
            cand = s.slice(from, from + 46);
            var sp1 = cand.lastIndexOf(' ');
            if(sp1 > 18) cand = cand.slice(0, sp1);
          }
          s = cand.replace(/^[,\s]+|[,\s]+$/g, '');
          if(!d[1].test(s)) continue;
        }
        if(used[s]) continue;                     // 同一句不重复补两个维度
        cands.push({ text: s, from: refs[r].id, len: s.length });
      }
    }
    if(!cands.length) return null;
    cands.sort(function(a, b){
      if(a.fromTitle !== b.fromTitle) return a.fromTitle ? -1 : 1;   // 标题优先
      return a.len - b.len;                                          // 再取短的
    });
    // 优先选以该维度词开头的片段，避免"standing in autumn birch forest"这种一鱼两吃
    var head = cands.filter(function(c){ return d[1].test(c.text.slice(0, 8)); });
    return head.length ? head[0] : cands[0];
  }

  // 补齐计划：先选一条能覆盖最多缺项的参考，从它成组补。
  // 否则会出现"场景取自 A、动作取自 B"的拼接——像竹林小径这种场景是跟撑伞侧行绑在一起的，
  // 只补场景不补动作，画面就散了。
  // 夜色/霓虹场景里，暖金日光类的色彩不采用——补进去会和画面打架
  function colorFits(need, text){
    if(!/夜|霓虹|雨|暮|凌晨|深夜/.test(need || '')) return true;
    return !/warm|golden|sunlight|daylight|amber/i.test(text || '');
  }

  function fillPlan(refs, gaps, need){
    var best = null, bestScore = -1;
    refs.forEach(function(e){
      var s = 0;
      gaps.forEach(function(g){ if(pickFill([e], g, {})) s++; });
      if(s > bestScore){ bestScore = s; best = e; }
    });

    var plan = [], used = {}, got = {};
    if(best){
      gaps.forEach(function(g){
        var f = pickFill([best], g, used);
        if(f && g === '色彩' && !colorFits(need, f.text)) f = null;
        if(!f) return;
        used[f.text] = true; got[g] = true;
        plan.push({ dim: g, text: f.text, from: best.id });
      });
    }
    gaps.forEach(function(g){
      if(got[g]) return;
      var f = pickFill(refs, g, used);
      if(f && g === '色彩' && !colorFits(need, f.text)) f = null;
      if(!f) return;
      used[f.text] = true; got[g] = true;
      plan.push({ dim: g, text: f.text, from: f.from });
    });

    return { plan: plan, missing: gaps.filter(function(g){ return !got[g]; }) };
  }


  function modelLine(model, aspect){
    if(model === 'mj')
      return '模型：Midjourney。提示词用英文书写；结尾必须带完整参数：--ar ' + aspect + ' --hd --raw --p';
    if(model === 'nai')
      return '模型：NovelAI。输出两段：正面 tag 串（英文、画质词在前、逗号分隔）+「Undesired content: …」负面段；建议分辨率 ' + NAI_RES[aspect] + '。';
    if(model === 'sd')
      return '模型：Stable Diffusion / Illustrious。输出两段：正面（英文 tag 串 + 质量词）+「Negative prompt: …」；建议分辨率 ' + NAI_RES[aspect] + '。';
    if(model === 'gpt')
      return '模型：GPT 图像（ChatGPT 生图）。用自然语言长句，不用参数、不写 negative prompt 段；要排除的元素直接写进句子。';
    return '模型：通用文生图。读库后自行判断最合适的写法（tag 串或自然语言），画幅按 ' + AR_LABEL[aspect] + '；不需要 MJ / SD / NAI 专有参数。';
  }

  function buildInstruction(need, feedback){
    var aspect = state.aspect;
    var sel = document.getElementById('modelSel');
    var model = modelFromNeed(need) || (sel ? sel.value : '') || '';

    var L = [];
    L.push('你是图像提示词写作助手。任务：先读库，再写一条可直接使用的提示词。');
    L.push('');
    L.push('【我的需求】');
    L.push(need.trim());
    L.push('');
    L.push('【目标模型与画幅】' + AR_LABEL[aspect]);
    L.push(modelLine(model, aspect));
    L.push('');
    L.push('【去哪里找参照】');
    L.push('库的位置：`PROMPT_MASTER.md` 与本页 `gallery.html` 在同一个文件夹，`cat_*.md` 也在这里。');
    L.push('（如果你当前的工作目录不是这个文件夹，先切过去，或向使用者确认路径。）');
    L.push('总表 `PROMPT_MASTER.md`；八类分类文件：`cat_人物.md`、`cat_场景.md`、`cat_构图.md`、');
    L.push('`cat_周边.md`、`cat_特效.md`、`cat_插画.md`、`cat_转译.md`、`cat_工具.md`。');
    L.push('每个条目前有锚点 `<a id="renwu-1"></a>`，下面紧跟「> 模型 / 用途」元信息与正文。');
    L.push('请按锚点读完整正文，不要只看标题或摘要——决定质感的是正文里的具体措辞、段落顺序和负面段写法。');
    L.push('找条目时先按关键词定位，例如 `grep -n "^### " PROMPT_MASTER.md | grep 产品`，再按锚点读那几条。');
    L.push('');
    L.push('【怎么挑条目】');
    L.push('- 挑 2–4 条，宁少勿多；条数多了几种写法会互相拉扯。');
    L.push('- 优先「同题材 + 同质感」：写真就找写实摄影类，别拿 3D CG 或厚涂当骨架。');
    L.push('- 模型语法不能混：Midjourney 的 --ar、NovelAI 的 Undesired content、SD 的 Negative prompt 不共用，只能挑同一种。');
    L.push('- 需求里没写的维度（场景 / 动作 / 光线 / 色彩），从挑中的条目里找现成写法补，不要自己编。');
    L.push('- 主体不从库里照搬：需求写了就按需求，没写就按场景需要决定要不要人。');
    L.push('');

    var ex = (document.getElementById('exclude') || {}).value || '';
    ex = ex.trim();
    if(ex){
      L.push('【要排除的】' + ex);
      L.push('不要写成 "no XXX"，改成正面的具体描述（例如用「瓶身实心不透明」代替「不要亚克力」）；');
      L.push('实在无法正面表达的，在最后用一句话集中说明。');
      L.push('');
    }

    var gaps = gapsOf(need);
    if(gaps.length){
      L.push('【我这次没写的维度】' + gaps.join('、'));
      L.push('从你挑中的条目里取现成写法补上，并保证这几项之间不打架（例如雨夜不要配暖金日光）。');
      L.push('');
    }
    if(feedback && feedback.trim()){
      L.push('【上一版的问题】');
      L.push(feedback.trim());
      L.push('这一版必须逐条解决上面的问题，其余部分保持不变；不要因为改一处就把整体改掉。');
      L.push('');
    }

    L.push('【输出要求】');
    var wide = (function(){ var q = aspect.split(':'); return (q[0] / q[1]) > 1; })();
    var reqs = [];
    reqs.push('读库、挑条目、读全文，然后动笔；不要只读摘要，也不要在结果里罗列你读了哪几条；');
    reqs.push('只输出最终提示词本身，不要标题、不要解释、不要输出分析过程，也不要用代码块包起来；');
    if(model === 'mj')       reqs.push('英文书写，' + (wide ? '80–140' : '60–120') + ' 个词；结尾参数完整，缺一不可；');
    else if(model === 'nai') reqs.push('英文 tag 串，' + (wide ? '50–100' : '40–90') + ' 个 tag，画质词在前；负面段独立成段；');
    else if(model === 'sd')  reqs.push('英文 tag 串 + 质量词，' + (wide ? '50–100' : '40–90') + ' 个 tag；Negative prompt 独立成段；');
    else if(model === 'gpt') reqs.push('自然语言长句，' + (wide ? '100–220' : '80–200') + ' 字（中文）或 80–150 词（英文）；');
    else                     reqs.push('自然语言或 tag 串，' + (wide ? '100–220' : '80–200') + ' 字；');
    reqs.push('学条目的写法（要素顺序、术语密度、怎么收尾），但画面内容必须按我的需求重写，不要复述参考里的场景和人物；');
    reqs.push('我的需求与参考冲突时以需求为准；需求里写「不要 X」的，要落成具体描述，不要只写 not X；');
    reqs.push('主次分明：主体与场景写足，光线与色调次之，配饰与细节最后；');
    reqs.push('不确定的细节留空，不要编造；');
    reqs.push('输出前自检：主体、场景、光线、色调、画幅 五项是否都落进了句子，读起来像不像我的需求。');
    reqs.forEach(function(r, i){ L.push((i + 1) + '. ' + r); });

    return L.join('\n');
  }

  document.getElementById('btnGen').onclick = function(){
    var need = document.getElementById('need').value.trim();
    var out = document.getElementById('outText');
    if(!need){ toast('先写一句需求'); return; }
    out.value = buildInstruction(need, '');
    out.scrollTop = 0;
    document.getElementById('outStale').textContent = '';
    document.getElementById('fbText').value = '';
    toast('已生成，复制给能读库的 AI');
  };

  document.getElementById('btnRegen').onclick = function(){
    var need = document.getElementById('need').value.trim();
    var fb = document.getElementById('fbText').value.trim();
    var out = document.getElementById('outText');
    if(!out.value){ toast('先生成一版，再写反馈'); return; }
    if(!fb){ toast('写一句哪里不对，比如「脸太假」「太亮」'); return; }
    if(!need){ toast('需求空了，先补上'); return; }
    out.value = buildInstruction(need, fb);
    out.scrollTop = 0;
    toast('已按反馈重写');
  };

  document.getElementById('btnCopyOut').onclick = function(){
    copy(document.getElementById('outText').value);
  };

  document.getElementById('btnClear').onclick = function(){
    picked = [];
    document.getElementById('need').value = '';
    document.getElementById('outText').value = '';
    document.getElementById('outText').style.height = '';
  };

  render(); renderSide(); renderActive(); renderAspect(); renderNeedHint();
  document.getElementById('need').addEventListener('input', renderNeedHint);
  if(location.hash === '#build') setMode('build');
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
