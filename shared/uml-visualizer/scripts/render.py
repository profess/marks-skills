#!/usr/bin/env python3
"""Draws a UML-style page of a code change from a JSON description. Needs only Python 3.8+."""

import argparse
import html
import json
import sys
from pathlib import Path

CHANGES = {"new": "new", "changed": "changed", "removed": "removed", "same": ""}
LINKS = ("owns", "uses", "extends", "implements")
STATUS = {
    "built": "Built",
    "partial": "Partly built",
    "planned": "Planned, not built yet",
}
MARKS = {"+ ": "add", "- ": "del", "~ ": "mod"}
MAX_SIDE_LABEL = 11  # letters that fit between two boxes of a row

THEME = """:root{color-scheme:light dark;--background:#fff;--foreground:#1c1c1f;--card:#fafafa;
--card-foreground:#1c1c1f;--muted-foreground:#63636b;--border:#d0d0d6;--success:#15803d;--warning:#b45309;
--destructive:#c81e1e;--radius:8px;--font-mono:ui-monospace,Menlo,Consolas,monospace}
@media(prefers-color-scheme:dark){:root{--background:#131315;--foreground:#ececef;--card:#1c1c1f;
--card-foreground:#ececef;--muted-foreground:#a0a0a9;--border:#45454d;--success:#4ade80;--warning:#fbbf24;
--destructive:#f87171}}
body{background:var(--background);color:var(--foreground);font-family:system-ui,sans-serif;
max-width:960px;margin:32px auto!important;padding:0 20px}
h1{font-size:20px;margin:0 0 4px}"""

CSS = """body{margin:0;font-size:13px;line-height:1.45}
.src{margin:0 0 10px;color:var(--muted-foreground)}.src b{color:var(--foreground)}
.key{display:flex;gap:6px 16px;flex-wrap:wrap;margin-bottom:8px;font-size:12px}
.key i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;
vertical-align:-1px;border:2px solid var(--border)}
.key svg{width:34px;height:10px;margin-right:6px;vertical-align:-1px;overflow:visible}
h2{font-size:15px;margin:26px 0 2px}.note{margin:0 0 14px;color:var(--muted-foreground)}
.d{position:relative;display:grid;column-gap:72px;align-items:start}
.d>svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.b{border:2px solid var(--border);border-radius:var(--radius);min-width:0;overflow-wrap:anywhere;
background:var(--card);color:var(--card-foreground)}
.new{border-color:var(--success)!important}.changed{border-color:var(--warning)!important}
.removed{border-color:var(--destructive)!important;border-style:dashed!important}
.b h3{margin:0;padding:6px 10px;font-size:13px}
.b.removed h3 span{text-decoration:line-through}
.b small{display:block;font-weight:400;color:var(--muted-foreground);font-size:11px}
.m{padding:6px 10px;border-top:1px solid var(--border);font-family:var(--font-mono);font-size:11.5px}
.m p{margin:0;padding-left:14px;position:relative;color:var(--muted-foreground)}
.m p[class]{color:inherit}.m p::before{position:absolute;left:0;font-weight:700}
.add::before{content:"+";color:var(--success)}.del::before{content:"-";color:var(--destructive)}
.mod::before{content:"~";color:var(--warning)}.m .del{text-decoration:line-through}
.rel{display:none;padding:6px 10px;border-top:1px solid var(--border);font-size:12px}.rel p{margin:0}
.l{position:absolute;transform:translate(-50%,-50%);font-size:11px;line-height:15px;
background:var(--background);padding:0 3px;white-space:nowrap}
@media(max-width:560px){.d{display:block}.b{margin-bottom:12px}.rel{display:block}.d>svg,.l,.key .ln{display:none}}"""

JS = r"""const NS='http://www.w3.org/2000/svg';
function marks(k){const f='var(--foreground)',b='var(--background)';
 const m=(id,w,h,rx,body)=>`<marker id="${id}${k}" viewBox="0 0 ${w} ${h}" refX="${rx}" refY="${h/2}" markerWidth="${w}" markerHeight="${h}" markerUnits="userSpaceOnUse" orient="auto">${body}</marker>`;
 return '<defs>'+m('arr',10,10,9,`<path d="M1 1L9 5L1 9" fill="none" stroke="${f}" stroke-width="1.3"/>`)
 +m('dia',16,10,0,`<path d="M0 5L8 0L16 5L8 10Z" fill="${f}"/>`)
 +m('tri',13,14,12,`<path d="M1 1L12 7L1 13Z" fill="${b}" stroke="${f}" stroke-width="1.3"/>`)+'</defs>';}
function line(svg,k,type,d){const e=document.createElementNS(NS,'path');e.setAttribute('d',d);
 e.setAttribute('fill','none');e.setAttribute('stroke','var(--foreground)');e.setAttribute('stroke-width','1.3');
 if(type=='uses'||type=='implements')e.setAttribute('stroke-dasharray','4 3');
 if(type=='owns')e.setAttribute('marker-start',`url(#dia${k})`);
 e.setAttribute('marker-end',`url(#${type=='uses'||type=='owns'?'arr':'tri'}${k})`);svg.append(e);return e;}
function draw(d,k){
 d.querySelectorAll(':scope>svg,.l').forEach(x=>x.remove());
 if(getComputedStyle(d).display!='grid')return;
 const D=d.getBoundingClientRect(),box={};
 d.querySelectorAll('.b').forEach(b=>{const q=b.getBoundingClientRect();
  box[b.dataset.id]={l:q.left-D.left,r:q.right-D.left,t:q.top-D.top,b:q.bottom-D.top,x:(q.left+q.right)/2-D.left,row:+b.dataset.row};});
 const svg=document.createElementNS(NS,'svg');svg.innerHTML=marks(k);d.append(svg);
 const links=JSON.parse(d.dataset.links).map(e=>({...e,A:box[e.from],B:box[e.to]}));
 const gap=parseFloat(getComputedStyle(d).rowGap)||0,ports={},lanes={},pairs={};
 // Links that arrive at the same box in the same style share one port and one lane.
 for(const e of links){
  if(e.A.row==e.B.row){const p=[e.from,e.to].sort().join('\n');(pairs[p]??=[]).push(e);continue;}
  e.down=e.A.row<e.B.row;const low=e.down?e.B:e.A;
  e.pa=`${e.from}\n${e.down?'b':'t'}`;e.pb=`${e.to}\n${e.down?'t':'b'}`;
  e.ka='out '+e.to+e.type;e.kb='in '+e.type;e.lane=e.to+'\n'+e.type;
  ((ports[e.pa]??={})[e.ka]??=[]).push(e.B.x);((ports[e.pb]??={})[e.kb]??=[]).push(e.A.x);
  e.gut=low.row;e.top=low.t;const g=lanes[low.row]??=[];if(!g.includes(e.lane))g.push(e.lane);}
 const mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
 const port=(p,key,b)=>{const s=Object.entries(ports[p]).sort((x,y)=>mean(x[1])-mean(y[1])).map(x=>x[0]);
  return b.l+(b.r-b.l)*(s.indexOf(key)+1)/(s.length+1);};
 const taken=Object.values(box).map(b=>({l:b.l,r:b.r,t:b.t,b:b.b})),paths=[];
 for(const e of links){const {A,B}=e;let p;
  if(A.row==B.row){const s=pairs[[e.from,e.to].sort().join('\n')],rt=A.r<=B.l,top=Math.max(A.t,B.t),bot=Math.min(A.b,B.b);
   const y=top+(bot-top)*(s.indexOf(e)+1)/(s.length+1);p=`M${rt?A.r:A.l} ${y}H${rt?B.l:B.r}`;e.side=true;}
  else{const xa=port(e.pa,e.ka,A),xb=port(e.pb,e.kb,B),g=lanes[e.gut];
   const y=e.top-gap+24+(gap-48)*(g.indexOf(e.lane)+1)/(g.length+1);
   p=Math.abs(xa-xb)<1?`M${xa} ${e.down?A.b:A.t}V${e.down?B.t:B.b}`:`M${xa} ${e.down?A.b:A.t}V${y}H${xb}V${e.down?B.t:B.b}`;}
  e.path=line(svg,k,e.type,p);}
 // Put each label at the first place on its line that is still free.
 for(const e of links){if(!e.label)continue;
  const L=document.createElement('span');L.className='l';L.textContent=e.label;d.append(L);
  const w=L.offsetWidth/2,h=L.offsetHeight/2,len=e.path.getTotalLength();let best;
  for(const f of [.5,.4,.6,.3,.7,.22,.78,.15,.85]){const q=e.path.getPointAtLength(len*f),y=q.y-(e.side?h+3:0);
   const r={l:q.x-w,r:q.x+w,t:y-h,b:y+h};best??=r;
   if(!taken.some(o=>r.l<o.r&&r.r>o.l&&r.t<o.b&&r.b>o.t)){best=r;break;}}
  taken.push(best);L.style.left=(best.l+w)+'px';L.style.top=(best.t+h)+'px';}
}
const all=()=>document.querySelectorAll('.d').forEach(draw);
document.querySelectorAll('.key svg').forEach((s,i)=>{s.innerHTML=marks('k'+i);line(s,'k'+i,s.dataset.type,'M0 5H34');});
all();addEventListener('resize',all);document.fonts.ready.then(all);"""


def text(value):
    return html.escape(str(value), quote=True)


def check(spec):
    """Returns every problem in the description, each as one sentence."""
    if not isinstance(spec, dict):
        return ["the file must hold one JSON object"]
    errors = []
    if not spec.get("title"):
        errors.append("title is missing")
    if spec.get("status") not in STATUS:
        errors.append(f"status must be one of {', '.join(STATUS)}")
    sections = spec.get("sections")
    if not isinstance(sections, list) or not sections:
        return errors + ["sections is missing or empty"]
    for number, section in enumerate(sections, 1):
        where = f"section {number}"
        if not section.get("title"):
            errors.append(f"{where}: title is missing")
        if not section.get("boxes"):
            errors.append(f"{where}: boxes is missing or empty")
        boxes, cells = {}, {}
        for box in section.get("boxes", []):
            name = box.get("id") or box.get("name") or "a box without id"
            missing = [key for key in ("id", "name", "change", "col", "row") if not box.get(key)]
            if missing:
                errors.append(f"{where}, {name}: missing {', '.join(missing)}")
                continue
            if box["change"] not in CHANGES:
                errors.append(f"{where}, {name}: change must be one of {', '.join(CHANGES)}")
            col, row = box["col"], box["row"]
            if type(col) is not int or type(row) is not int or not 1 <= col <= 3 or row < 1:
                errors.append(f"{where}, {name}: col must be 1 to 3 and row 1 or more")
                continue
            if name in boxes:
                errors.append(f"{where}: two boxes have the id {name}")
            if (col, row) in cells:
                errors.append(f"{where}: {name} and {cells[col, row]} are both at col {col}, row {row}")
            boxes[name] = (col, row)
            cells[col, row] = name
        for link in section.get("links", []):
            start, end = link.get("from"), link.get("to")
            name = f"{where}, link {start} to {end}"
            if link.get("type") not in LINKS:
                errors.append(f"{name}: type must be one of {', '.join(LINKS)}")
            unknown = [str(box) for box in (start, end) if box not in boxes]
            if unknown:
                errors.append(f"{name}: no usable box with id {', '.join(unknown)}")
                continue
            if start == end:
                errors.append(f"{name}: a box can't link to itself; write it as a member")
                continue
            (col_a, row_a), (col_b, row_b) = boxes[start], boxes[end]
            if row_a == row_b:
                between = [(col, row_a) for col in range(min(col_a, col_b) + 1, max(col_a, col_b))]
                if len(link.get("label", "")) > MAX_SIDE_LABEL:
                    errors.append(f"{name}: the label is longer than {MAX_SIDE_LABEL} letters")
            else:  # the line leaves the upper box straight down and turns just above the lower one
                col = col_a if row_a < row_b else col_b
                between = [(col, row) for row in range(min(row_a, row_b) + 1, max(row_a, row_b))]
            hit = [cells[cell] for cell in between if cell in cells]
            if hit:
                errors.append(f"{name}: would run through {', '.join(hit)}; move a box")
    return errors


def draw_box(box, links, names):
    members = ""
    for member in box.get("members", []):
        mark = MARKS.get(member[:2])
        members += f'<p class="{mark}">{text(member[2:])}</p>' if mark else f"<p>{text(member)}</p>"
    # Narrow screens show the links as text, because lines need the columns.
    relations = "".join(
        f"<p>→ {text(link.get('label') or link['type'])}: {text(names[link['to']])}</p>"
        for link in links
        if link["from"] == box["id"]
    )
    small = " · ".join(part for part in (CHANGES[box["change"]], text(box.get("kind", ""))) if part)
    return (
        f'<div class="b {box["change"]}" data-id="{text(box["id"])}" data-row="{box["row"]}"'
        f' style="grid-column:{box["col"]};grid-row:{box["row"]}">'
        f'<h3><span>{text(box["name"])}</span><small>{small}</small></h3>'
        + (f'<div class="m">{members}</div>' if members else "")
        + (f'<div class="rel">{relations}</div>' if relations else "")
        + "</div>"
    )


def draw_section(section):
    boxes, links = section["boxes"], section.get("links", [])
    names = {box["id"]: box["name"] for box in boxes}
    rows = {box["id"]: box["row"] for box in boxes}
    lanes = {}
    for link in links:
        if rows[link["from"]] != rows[link["to"]]:
            gutter = max(rows[link["from"]], rows[link["to"]])
            lanes.setdefault(gutter, set()).add((link["to"], link["type"]))
    gap = 48 + 10 * max((len(lane) for lane in lanes.values()), default=0)
    columns = max(2, *(box["col"] for box in boxes))  # a lone box needn't fill the page
    note = f'<p class="note">{text(section["note"])}</p>' if section.get("note") else ""
    return (
        f'<h2>{text(section["title"])}</h2>{note}'
        f'<div class="d" data-links="{text(json.dumps(links))}"'
        f' style="grid-template-columns:repeat({columns},minmax(0,1fr));row-gap:{gap}px">'
        + "".join(draw_box(box, links, names) for box in boxes)
        + "</div>"
    )


def draw_page(spec, embed):
    changes = {box["change"] for section in spec["sections"] for box in section["boxes"]}
    types = {link["type"] for section in spec["sections"] for link in section.get("links", [])}
    key = "".join(
        f'<span><i class="{change}"></i>{label or "unchanged"}</span>'
        for change, label in CHANGES.items()
        if change in changes
    ) + "".join(
        f'<span class="ln"><svg data-type="{kind}"></svg>{kind}</span>' for kind in LINKS if kind in types
    )
    source = f" · {text(spec['source'])}" if spec.get("source") else ""
    return (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{text(spec['title'])}</title><style>{'' if embed else THEME}{CSS}</style></head><body>"
        + ("" if embed else f"<h1>{text(spec['title'])}</h1>")
        + f'<p class="src"><b>{STATUS[spec["status"]]}</b>{source}</p><div class="key">{key}</div>'
        + "".join(draw_section(section) for section in spec["sections"])
        + f"<script>{JS}</script></body></html>\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path, help="the JSON description")
    parser.add_argument("-o", "--output", type=Path, required=True, help="the HTML file to write")
    parser.add_argument("--embed", action="store_true", help="leave out title and colors, for html_render")
    args = parser.parse_args()
    try:
        spec = json.loads(args.spec.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        sys.exit(f"can't read {args.spec}: {error}")
    errors = check(spec)
    if errors:
        sys.exit("\n".join(["Nothing was drawn. Fix these:"] + [f"- {error}" for error in errors]))
    args.output.write_text(draw_page(spec, args.embed), encoding="utf-8")
    print(args.output.resolve())


if __name__ == "__main__":
    main()
