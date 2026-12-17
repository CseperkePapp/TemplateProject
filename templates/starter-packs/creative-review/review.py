"""Creative review starter. Python 3.10+ standard library only."""
import argparse, base64, hashlib, html, json, os, re, shutil, tempfile
from pathlib import Path
from urllib.parse import urlsplit
from string import Template
from xml.etree import ElementTree
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == "creative-review" and (HERE/"project.json").exists() else Path.cwd()
WORK = ROOT/"creative-review"
ITEMS = WORK/"items"
CONFIG = WORK/"project.json"
STATE = WORK/"CURRENT-STATE.json"
RULE = """## Creative review

For creative work in this project, always read and apply [Creative Review](creative-review/SKILL.md), even for a short request such as “next” or a single correction. Start with creative-review/CURRENT-STATE.json and DESIGN-MEMORY.md. Keep the report self-contained. Preserve source quality, approval boundaries and unrelated work.
"""
def require(ok, msg):
    if not ok: raise ValueError(msg)

def safe(root, rel):
    path=(root/rel).resolve()
    require(path.is_relative_to(root.resolve()),f"Path outside project scope: {rel}")
    return path

def read(f): return json.loads(f.read_text(encoding="utf-8-sig"))
def write(f, text):
    f.parent.mkdir(parents=True,exist_ok=True)
    data=text.encode("utf8")
    if f.exists() and f.read_bytes()==data: return
    with tempfile.NamedTemporaryFile(dir=f.parent,delete=False) as t: t.write(data)
    try: os.replace(t.name,f)
    finally: Path(t.name).unlink(missing_ok=True)
def save(f,x): write(f,json.dumps(x,ensure_ascii=False,indent=2)+"\n")
def valid(key):
    require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,60}",key), "Use a short alphanumeric ID, e.g. 11B")
    return key

def init(a):
    require(not STATE.exists(),"Existing handoff found. Preserve it before initialization.")
    require(not CONFIG.exists(),"Already initialized. Edit project.json instead.")
    for name in ("review.py","report.html","SKILL.md","DESIGN-MEMORY.md","README.md","browser.cjs"):
        dest=safe(ROOT,"creative-review/"+name)
        source=HERE/name
        if source.resolve()!=dest:
            require(not dest.exists() or dest.read_bytes()==source.read_bytes(),f"Conflict: {dest}")
    WORK.mkdir(exist_ok=True)
    for name in ("review.py","report.html","SKILL.md","DESIGN-MEMORY.md","README.md","browser.cjs"):
        if (HERE/name).resolve()!=(WORK/name).resolve(): shutil.copyfile(HERE/name,WORK/name)
    agent=safe(ROOT,"AGENTS.md")
    old=agent.read_text(encoding="utf8") if agent.exists() else ""
    if "creative-review/SKILL.md" not in old: write(agent,old.rstrip()+"\n\n"+RULE if old else RULE)
    save(STATE,dict(active=None,next="Create the first item",decisions=[],blockers=[],checks=[],sync="local"))
    save(CONFIG,dict(title=a.title,subtitle="Creative review",language="en",accent="#e7b77d",order=[],
        labels=dict(contents="Contents",views="Options",frames="Sequence",notes="Direction",script="Script",planned="Planned",close="Close",next="Next",previous="Previous")))
    print("Initialized",WORK)

def add(a):
    cfg=read(CONFIG);key=valid(a.id)
    folder=safe(ITEMS,key)
    require(not folder.exists() and key.casefold() not in [x.casefold() for x in cfg["order"]],"Existing ID")
    for sub in ("references","sources","v01"): (folder/sub).mkdir(parents=True,exist_ok=True)
    write(folder/"TASK.md",f"# {key} · {a.title}\n\n## Brief\n\n## Source and continuity\n\n## Constraints and acceptance\n\n## Open decisions\n")
    write(folder/"script.txt","")
    save(folder/"item.json",dict(title=a.title,tag="",summary="",publish=False,links=[],views=[],frames=[],notes=[],script="script.txt"))
    save(folder/"status.json",dict(source_version="v01",draft="started",artist="pending",client="pending",validation="pending",delivery="pending",provenance=[]))
    cfg["order"].append(key);save(CONFIG,cfg)
    state=read(STATE);state.update(active=key,next="Review brief and sources",checks=[],sync="local");save(STATE,state)
    print(folder)

def doc(a):
    with ZipFile(a.file) as z: root=ElementTree.fromstring(z.read("word/document.xml"))
    lines=["".join("\n" if n.tag.split("}")[-1]=="br" else "\t" if n.tag.split("}")[-1]=="tab" else n.text or ""
         for n in p.iter() if n.tag.split("}")[-1] in ("t","br","tab")) for p in root.findall(".//{*}p")]
    require(0<=a.first<=a.last<len(lines),"Check zero-based inclusive paragraph range")
    selected=lines[a.first:a.last+1]
    if not a.id:
        for i,line in enumerate(selected,a.first): print(i,line[:100])
        return
    folder=safe(ITEMS,valid(a.id));dest=safe(folder,read(folder/"item.json")["script"])
    require(not dest.exists() or not dest.stat().st_size,"Script already has content")
    write(dest,"\n\n".join(selected))

def esc(x): return html.escape(str(x),quote=True)
def build(a):
    cfg=read(CONFIG);labels=cfg["labels"];order=cfg["order"]
    require(len(order)==len(set(k.casefold() for k in order)),"Duplicate IDs")
    require(re.fullmatch("#[0-9a-fA-F]{6}",cfg["accent"]),"Use a six digit hex accent")
    menu=[];chapters=[];assets={};total=0
    def gallery(items,heading,folder):
        if not items:return ""
        tabs=[];frames=[]
        for i,view in enumerate(items):
            path=safe(folder,view["file"])
            require(path.suffix.lower() in (".png",".jpg",".jpeg",".webp"),f"Use PNG, JPEG or WebP: {path}")
            data=path.read_bytes();mime=None
            if data.startswith(b"\x89PNG\r\n\x1a\n") and b"IEND" in data[-12:]:mime="png"
            if data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9"):mime="jpeg"
            if data.startswith(b"RIFF") and data[8:12]==b"WEBP":mime="webp"
            require(mime,f"Invalid image: {path}")
            asset=hashlib.sha256(data).hexdigest()
            if asset not in assets:assets[asset]="data:image/"+mime+";base64,"+base64.b64encode(data).decode()
            label=esc(view["label"]);caption=esc(view.get("caption",""))
            require(label.strip(),"Each option needs a label")
            tabs.append(f'<button aria-pressed="{str(i==0).lower()}">{label}</button>')
            frames.append(f'<figure{"" if i==0 else " hidden"}><button class="zoom" aria-label="{label}"><img data-asset="{asset}" alt="{esc(view.get("alt",view["label"]))}"></button><figcaption>{caption or label}</figcaption></figure>')
        bar='<div class="tabs">'+''.join(tabs)+'</div>' if len(tabs)>1 else ''
        return f'<section class="gallery"><h3>{esc(heading)}</h3>{bar}{"".join(frames)}</section>'
    for key in order:
        folder=safe(ITEMS,valid(key));item=read(folder/"item.json")
        title=esc(item["title"]);require(title.strip(),key+" needs a title")
        ident="item-"+key
        require(type(item["publish"]) is bool,"publish must be true or false")
        if not item["publish"]:
            menu.append(f'<span><b>{key}</b>{title} · {esc(labels["planned"])}</span>')
            continue
        total+=1
        menu.append(f'<a href="#{ident}"><b>{key}</b>{title}</a>')
        links=[]
        for link in item["links"]:
            url=urlsplit(link["url"])
            require(url.scheme=="https" and url.hostname,"External links require HTTPS")
            links.append(f'<a class="media" target="_blank" rel="noopener noreferrer" href="{esc(link["url"])}">{esc(link["label"])}</a>')
        views=gallery(item["views"],labels["views"],folder)
        frames=gallery(item["frames"],labels["frames"],folder)
        notes="".join(f'<h4>{esc(n["heading"])}</h4><p>{esc(n["text"])}</p>' for n in item["notes"])
        script=safe(folder,item["script"]).read_text(encoding="utf-8-sig").strip() if item.get("script") else ""
        require(views or frames or notes or script,key+" has no review content")
        chapters.append(f'''<article id="{ident}"><small>{key} &nbsp; / &nbsp; {esc(item["tag"])}</small>
<h2>{title}</h2>{"".join(links)}<p class="lead">{esc(item["summary"])}</p>{views}{frames}
{("<h3>"+esc(labels["notes"])+"</h3>"+notes) if notes else ""}
{('<details><summary>'+esc(labels["script"])+'</summary><div>'+esc(script)+'</div></details>') if script else ""}</article>''')
    require(total,"Set publish to true on at least one review item")
    fields={k:esc(v) for k,v in labels.items()}
    fields.update(title=esc(cfg["title"]),subtitle=esc(cfg["subtitle"]),lang=esc(cfg["language"]),accent=cfg["accent"],
           count=total,menu="".join(menu),chapters="".join(chapters),assets=json.dumps(assets,separators=(',',':')))
    result=Template((WORK/"report.html").read_text(encoding="utf8")).substitute(fields)
    print(total,"items,",len(assets),"unique images,",len(result.encode()),"bytes",hashlib.sha256(result.encode()).hexdigest()[:16])
    if a.action=="build": write(safe(WORK,"Review.html"),result)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    p=sub.add_parser("init");p.add_argument("title")
    p=sub.add_parser("add");p.add_argument("id");p.add_argument("title")
    for n in ("build","check","status"):sub.add_parser(n)
    p=sub.add_parser("handoff");p.add_argument("id");p.add_argument("next");p.add_argument("--decision",action="append");p.add_argument("--blocker",action="append");p.add_argument("--checked",action="append");p.add_argument("--sync")
    p=sub.add_parser("docx");p.add_argument("file");p.add_argument("first",type=int);p.add_argument("last",type=int);p.add_argument("--id")
    a=parser.parse_args()
    if a.action=="init":init(a)
    elif a.action=="add":add(a)
    elif a.action=="docx":doc(a)
    elif a.action=="status":print(STATE.read_text(encoding="utf8"))
    elif a.action=="handoff":
        require(a.id in read(CONFIG)["order"],"Unknown item")
        state=read(STATE);state.update(active=a.id,next=a.next,checks=a.checked or [],blockers=a.blocker or [],sync=a.sync or "unverified")
        state["decisions"]=(state["decisions"]+(a.decision or []))[-8:]
        save(STATE,state)
    else:build(a)

if __name__=="__main__":main()
