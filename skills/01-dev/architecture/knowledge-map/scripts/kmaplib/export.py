"""Graph exports: node-link JSON, GraphML, Cypher (Neo4j, FalkorDB), DOT and a self-contained HTML view.

Everything is written inside <root>/kmap-out/ and nothing is fetched from the network.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from . import guard, store

FORMATS = {"json": "kmap-graph.json", "graphml": "kmap.graphml", "cypher": "kmap.cypher", "dot": "kmap.dot", "html": "kmap.html"}


def _load(conn) -> tuple[list[dict], list[dict]]:
    nodes = [dict(r) for r in conn.execute("SELECT id, kind, label, file, line, community, degree FROM nodes ORDER BY id")]
    edges = [dict(r) for r in conn.execute("SELECT source, relation, target, tier, confidence, file, line, origin FROM edges ORDER BY source, relation, target")]
    return nodes, edges


def _cy(s: object) -> str:
    return str(s).replace("\\", "\\\\").replace("'", "\\'").replace("\n", " ")


def _rel(name: str) -> str:
    return re.sub(r"[^A-Z0-9_]", "_", name.upper()) or "RELATED"


def _json(nodes, edges, truncated=False) -> str:
    return json.dumps({"directed": True, "truncated": truncated, "nodes": nodes, "links": [dict(e) for e in edges]}, ensure_ascii=False)


def _graphml(nodes, edges) -> str:
    keys = [("d0", "node", "kind"), ("d1", "node", "label"), ("d2", "node", "file"), ("d3", "node", "line"), ("d4", "node", "community"),
            ("d5", "edge", "relation"), ("d6", "edge", "tier"), ("d7", "edge", "confidence")]
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">']
    out += [f'<key id="{i}" for="{f}" attr.name="{n}" attr.type="string"/>' for i, f, n in keys]
    out.append('<graph id="kmap" edgedefault="directed">')
    for n in nodes:
        out.append(f'<node id="{xml_escape(n["id"], {chr(34): "&quot;"})}"><data key="d0">{xml_escape(n["kind"])}</data><data key="d1">{xml_escape(n["label"])}</data>'
                   f'<data key="d2">{xml_escape(n["file"] or "")}</data><data key="d3">{n["line"] or 0}</data><data key="d4">{n["community"]}</data></node>')
    for i, e in enumerate(edges):
        q = {chr(34): "&quot;"}
        out.append(f'<edge id="e{i}" source="{xml_escape(e["source"], q)}" target="{xml_escape(e["target"], q)}"><data key="d5">{xml_escape(e["relation"])}</data>'
                   f'<data key="d6">{e["tier"]}</data><data key="d7">{e["confidence"]}</data></edge>')
    out += ["</graph>", "</graphml>"]
    return "\n".join(out) + "\n"


def _cypher(nodes, edges) -> str:
    out = ["// kmap export for Neo4j or FalkorDB: run each statement in order"]
    for n in nodes:
        label = re.sub(r"[^A-Za-z0-9]", "", n["kind"].title()) or "Node"
        out.append(f"CREATE (:{label} {{id: '{_cy(n['id'])}', label: '{_cy(n['label'])}', file: '{_cy(n['file'] or '')}', line: {int(n['line'] or 0)}, community: {int(n['community'])}}});")
    for e in edges:
        out.append(f"MATCH (a {{id: '{_cy(e['source'])}'}}), (b {{id: '{_cy(e['target'])}'}}) "
                   f"CREATE (a)-[:{_rel(e['relation'])} {{tier: '{e['tier']}', confidence: {e['confidence']}}}]->(b);")
    return "\n".join(out) + "\n"


def _dot(nodes, edges) -> str:
    q = lambda s: '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'
    out = ["digraph kmap {", "  rankdir=LR;"]
    out += [f"  {q(n['id'])} [label={q(n['label'])}];" for n in nodes]
    out += [f"  {q(e['source'])} -> {q(e['target'])} [label={q(e['relation'] + ' ' + e['tier'])}];" for e in edges]
    out.append("}")
    return "\n".join(out) + "\n"


_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>kmap graph</title>
<style>body{margin:0;font:13px system-ui,sans-serif;background:#10141a;color:#dde3ea}#tip{position:fixed;left:8px;top:8px;background:#1b222c;padding:6px 8px;border-radius:4px;max-width:46ch}canvas{display:block}</style></head>
<body><div id="tip">kmap: __N__ nodes, __E__ edges__TRUNC__. Hover a node. Colour = community; dashed = inferred or ambiguous.</div><canvas id="c"></canvas>
<script id="kmap-data" type="application/json">__DATA__</script>
<script>
const data=JSON.parse(document.getElementById("kmap-data").textContent),cv=document.getElementById("c"),cx=cv.getContext("2d");
function fit(){cv.width=innerWidth;cv.height=innerHeight}fit();addEventListener("resize",fit);
const idx=new Map(),N=data.nodes.map((n,i)=>(idx.set(n.id,i),{...n,x:Math.random()*cv.width,y:Math.random()*cv.height,vx:0,vy:0}));
const L=data.links.map(l=>({s:idx.get(l.source),t:idx.get(l.target),tier:l.tier,rel:l.relation})).filter(l=>l.s!==undefined&&l.t!==undefined);
const hue=c=>c<0?0:(c*47)%360;let hover=-1,t=0;
function step(){const k=40;for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length&&j<i+60;j++){const a=N[i],b=N[j];let dx=a.x-b.x,dy=a.y-b.y,d=dx*dx+dy*dy+.1;const f=900/d;a.vx+=dx*f;a.vy+=dy*f;b.vx-=dx*f;b.vy-=dy*f}
for(const l of L){const a=N[l.s],b=N[l.t];const dx=b.x-a.x,dy=b.y-a.y;a.vx+=dx*.002;a.vy+=dy*.002;b.vx-=dx*.002;b.vy-=dy*.002}
for(const n of N){n.vx+=(cv.width/2-n.x)*.0008;n.vy+=(cv.height/2-n.y)*.0008;n.x+=n.vx*=.82;n.y+=n.vy*=.82}}
function draw(){cx.clearRect(0,0,cv.width,cv.height);for(const l of L){const a=N[l.s],b=N[l.t];cx.strokeStyle="#33404f";cx.setLineDash(l.tier==="extracted"?[]:[3,3]);cx.beginPath();cx.moveTo(a.x,a.y);cx.lineTo(b.x,b.y);cx.stroke()}
cx.setLineDash([]);N.forEach((n,i)=>{cx.fillStyle="hsl("+hue(n.community)+",65%,60%)";cx.beginPath();cx.arc(n.x,n.y,2+Math.min(8,Math.sqrt(n.degree||1)),0,6.3);cx.fill();if(i===hover){cx.strokeStyle="#fff";cx.stroke()}})}
function loop(){if(t++<400)step();draw();requestAnimationFrame(loop)}loop();
cv.addEventListener("mousemove",e=>{hover=-1;for(let i=0;i<N.length;i++){const n=N[i];if((n.x-e.offsetX)**2+(n.y-e.offsetY)**2<64){hover=i;break}}
document.getElementById("tip").textContent=hover<0?"kmap graph":N[hover].label+" ("+N[hover].kind+") "+(N[hover].file||"")+":"+(N[hover].line||"")});
</script></body></html>
"""


def export(root: Path, fmt: str, out_name: str = "kmap-out", max_nodes: int = 800) -> Path:
    if fmt not in FORMATS:
        raise ValueError(f"unknown format {fmt!r}; choose one of {', '.join(sorted(FORMATS))}")
    root = Path(root).resolve()
    out = guard.safe_out_dir(root, out_name)
    conn = store.connect(store.db_path(out))
    try:
        nodes, edges = _load(conn)
    finally:
        conn.close()
    target = guard.safe_file(out, FORMATS[fmt])
    if fmt == "html":
        truncated = len(nodes) > max_nodes
        if truncated:  # keep the most connected nodes so the view stays responsive
            keep = {n["id"] for n in sorted(nodes, key=lambda n: (-(n["degree"] or 0), n["id"]))[:max_nodes]}
            nodes = [n for n in nodes if n["id"] in keep]
            edges = [e for e in edges if e["source"] in keep and e["target"] in keep]
        data = _json(nodes, edges, truncated).replace("</", "<\\/")
        text = (_HTML.replace("__N__", str(len(nodes))).replace("__E__", str(len(edges)))
                .replace("__TRUNC__", " (largest hubs only)" if truncated else "").replace("__DATA__", data))
    else:
        text = {"json": _json, "graphml": _graphml, "cypher": _cypher, "dot": _dot}[fmt](nodes, edges)
    target.write_text(text, encoding="utf-8")
    return target
