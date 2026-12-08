# Talentful case study: Principal GTM Recruiter. Used by app.py (Streamlit) and build_preview.py.
INK, CORAL, LILAC, MINT, PALE = "#000000", "#C9A646", "#8C6D1F", "#E6C766", "#141414"
COLS = ["ink", "coral", "lilac", "mint"]
HEX = {"ink": INK, "coral": CORAL, "lilac": LILAC, "mint": MINT}

CSS = f"""
.cs {{ font-family:'Helvetica Neue', Arial, sans-serif; color:#1F1E2E; max-width:1150px; margin:0 auto; }}
.cs p, .cs li {{ line-height:1.6; color:#1F1E2E; }}
.cs .banner {{ background:{INK}; border-radius:14px 14px 0 0; padding:1.9rem 2.2rem 1.6rem; position:relative; overflow:hidden; }}
.cs .stripe {{ height:6px; background:linear-gradient(90deg,#8C6D1F,#E6C766,#8C6D1F); border-radius:0 0 14px 14px; margin-bottom:1.2rem; }}
.cs .tag {{ display:inline-block; background:#7C3AED; color:#FFFFFF; font-weight:800; font-size:0.95rem; letter-spacing:0.06em; text-transform:uppercase; padding:0.35rem 0.8rem; border-radius:6px; }}
.cs .btitle {{ color:#FFFFFF; font-size:2.1rem; font-weight:800; margin:0.8rem 0 0.4rem; line-height:1.2; max-width:680px; }}
.cs .btitle .co {{ color:#C4B5FD; }}
.cs .bsub {{ color:#D6CCF2; font-size:1.05rem; max-width:660px; }}
.cs .by {{ color:#FFFFFF; margin-top:1rem; font-size:0.95rem; }}
.cs .by a {{ color:#C4B5FD; text-decoration:none; font-weight:700; }}
.cs .orbs {{ position:absolute; right:30px; top:26px; width:280px; height:150px; }}
.cs .orb {{ position:absolute; border-radius:50%; }}
.cs .kpis {{ display:grid; grid-template-columns:repeat(4,1fr); gap:0.9rem; margin:0 0 1.2rem; }}
.cs .kpi {{ background:{PALE}; border-top:6px solid {CORAL}; border-radius:8px; padding:0.9rem 1rem; }}
.cs .kpi .v {{ font-size:1.7rem; font-weight:800; color:{INK}; }}
.cs .kpi .l {{ font-size:0.85rem; color:#5A5870; }}
.cs .nav {{ display:flex; flex-wrap:wrap; gap:0.45rem; margin:0 0 1.4rem; }}
.cs .nav a {{ text-decoration:none; font-weight:700; font-size:0.86rem; padding:0.5rem 0.85rem; border-radius:8px; color:#FFFFFF; }}
.cs .c-ink {{ background:{INK}; color:#FFFFFF; }} .cs .c-coral {{ background:{CORAL}; color:#FFFFFF; }}
.cs .c-lilac {{ background:{LILAC}; color:#FFFFFF; }} .cs .c-mint {{ background:{MINT}; color:#FFFFFF; }}
.cs .nav a.c-ink, .cs .nav a.c-coral, .cs .nav a.c-lilac, .cs .nav a.c-mint {{ color:#FFFFFF; }}
.cs .block {{ border:1px solid #E4DCFA; border-radius:12px; overflow:hidden; margin:0 0 1.6rem; background:#FFFFFF; scroll-margin-top:70px; }}
.cs .bh {{ padding:0.7rem 1.1rem; font-weight:800; font-size:1.05rem; color:#FFFFFF; }}
.cs .bh small {{ display:block; font-weight:700; font-size:0.72rem; letter-spacing:0.12em; opacity:0.85; }}
.cs .bb {{ padding:1rem 1.2rem 1.1rem; }}
.cs .cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0.8rem; margin:0.4rem 0 0.9rem; }}
.cs .cards.two {{ grid-template-columns:repeat(2,1fr); }}
.cs .cards.four {{ grid-template-columns:repeat(4,1fr); }}
.cs .card {{ background:#FFFFFF; border:1px solid #ECEAF5; border-top:5px solid {LILAC}; border-radius:8px; padding:0.8rem 0.9rem; }}
.cs .card.t-coral {{ border-top-color:{CORAL}; }} .cs .card.t-mint {{ border-top-color:{MINT}; }} .cs .card.t-ink {{ border-top-color:{INK}; }}
.cs .card h4 {{ margin:0 0 0.35rem; font-size:0.98rem; color:{INK}; }}
.cs .card div, .cs .card li {{ font-size:0.9rem; color:#3D3B52; }}
.cs .card ul {{ margin:0; padding-left:1.1rem; }}
.cs table.t {{ width:100%; border-collapse:collapse; margin:0.3rem 0 0.9rem; font-size:0.92rem; }}
.cs table.t th {{ background:{INK}; color:#FFFFFF; text-align:left; padding:0.55rem 0.7rem; }}
.cs table.t td {{ border-bottom:1px solid #EEE; padding:0.55rem 0.7rem; vertical-align:top; color:#1F1E2E; }}
.cs table.t tr:nth-child(even) td {{ background:{PALE}; }}
.cs .note {{ background:#F1EBFF; border-left:5px solid {CORAL}; padding:0.75rem 1rem; border-radius:6px; margin:0.5rem 0 0; color:#3B1A72; }}
.cs .code {{ background:#F7F6FC; border:1px solid #E4DCFA; border-radius:6px; padding:0.6rem 0.8rem; font-family:Menlo,Consolas,monospace; font-size:0.82rem; color:#2A2548; white-space:pre-wrap; margin:0.3rem 0 0.8rem; }}
.cs .lbl {{ font-weight:800; font-size:0.85rem; color:{LILAC}; margin-top:0.4rem; }}
.cs .bars {{ margin:0.4rem 0 0.9rem; }}
.cs .brow {{ display:grid; grid-template-columns:170px 1fr 70px; gap:0.6rem; align-items:center; margin:0.3rem 0; font-size:0.9rem; }}
.cs .btrack {{ background:#ECE6FB; border-radius:6px; height:20px; overflow:hidden; }}
.cs .bfill {{ height:20px; border-radius:6px; background:linear-gradient(90deg,{LILAC},{CORAL}); }}
.cs .flow {{ display:flex; flex-wrap:wrap; gap:0.4rem; align-items:center; margin:0.4rem 0 0.9rem; }}
.cs .step {{ background:{PALE}; border:1px solid #D9CCF8; border-radius:8px; padding:0.45rem 0.7rem; font-weight:700; font-size:0.86rem; color:{INK}; }}
.cs .arr {{ color:{CORAL}; font-weight:800; }}
.cs .pb {{ background:{INK}; border-radius:10px; padding:1rem 1.2rem; color:#FFFFFF; margin:0.3rem 0 0.9rem; }}
.cs .pb b, .cs .pb li, .cs .pb p {{ color:#FFFFFF; }}
.cs .pb a {{ color:#C4B5FD; font-weight:800; text-decoration:none; }}
.cs .footer {{ background:{INK}; color:#D6CCF2; text-align:center; font-size:0.85rem; padding:0.8rem; border-radius:10px; margin-top:0.6rem; }}
.cs .footer a {{ color:#C4B5FD; text-decoration:none; }}
@media (max-width:800px) {{ .cs .kpis, .cs .cards, .cs .cards.four {{ grid-template-columns:repeat(2,1fr); }} .cs .orbs {{ display:none; }} .cs .btitle {{ font-size:1.6rem; }} .cs .brow {{ grid-template-columns:110px 1fr 55px; }} }}
"""


DARK = """
.cs { color:#E5E4E2; }
.cs p, .cs li, .cs div { color:#E5E4E2; }
.cs b, .cs strong { color:#FFFFFF; }
.cs .banner { background:radial-gradient(ellipse at top right,#1A1A1A 0%,#000000 60%); border:1px solid #3B3320; border-bottom:none; }
.cs .tag { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; color:#1A1200 !important; }
.cs .btitle { color:#FFFFFF; }
.cs .btitle .co { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .bsub { color:#C9C9CC; } .cs .by, .cs .by b { color:#F4F4F6; } .cs .by a { color:#E8C872; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#E5E4E2,#C0C0C4,#FBF5B7,#AA771C) !important; height:6px; }
.cs .kpi { background:#0E0E0E; border:1px solid #2A2A2A; border-top:4px solid #BF953F; }
.cs .kpi:nth-child(even) { border-top-color:#C0C0C4; }
.cs .kpi .v { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi:nth-child(even) .v { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi .l { color:#B4B5B9; }
.cs .nav a { color:#111111 !important; font-weight:800; border:none; }
.cs .nav a.c-ink, .cs .nav a.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); }
.cs .nav a.c-coral, .cs .nav a.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .block { background:#0A0A0A; border:1px solid #2B2618; }
.cs .bh, .cs .bh small { color:#111111; }
.cs .bh.c-coral, .cs .bh.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .bh.c-ink, .cs .bh.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); border-bottom:none; }
.cs .card { background:#121212; border:1px solid #2A2A2A; border-top:3px solid #BF953F; }
.cs .card:nth-child(even) { border-top-color:#C0C0C4; }
.cs .card h4 { color:#E8C872; } .cs .card:nth-child(even) h4 { color:#E5E4E2; }
.cs .card div, .cs .card li { color:#D4D4D6; }
.cs table.t thead tr { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs table.t th { background:transparent; color:#1A1200; }
.cs table.t td { color:#E5E4E2; border-bottom:1px solid #26231A; background:#0A0A0A; }
.cs table.t tr:nth-child(even) td { background:#141414; }
.cs .note { background:#141109; border-left:4px solid #BF953F; color:#F3E3B0; }
.cs .code { background:#111111; border:1px solid #3A3A3E; color:#E5E4E2; }
.cs .lbl { color:#C0C0C4; }
.cs .step { background:#141414; border:1px solid #BF953F; color:#F4F4F6; } .cs .arr { color:#E8C872; }
.cs .pb { background:#0E0E0E; border:1px solid #C0C0C4; } .cs .pb a { color:#E8C872; }
.cs .footer { background:#000000; border:1px solid #3B3320; color:#B4B5B9; } .cs .footer a { color:#E8C872; }
.cs .orb { opacity:0.95; }
.cs .btitle .pl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card h4 { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card:nth-child(even) h4 { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .lbl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#70737A,#FFFFFF,#8D9096,#FBF5B7,#AA771C) !important; }
.cs .kpi:nth-child(even) { border-top-color:#A7A9AE; }
.cs .card:nth-child(even) { border-top-color:#A7A9AE; }
.cs .ctag { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; color:#111 !important; margin-top:8px; font-size:0.85rem; }
.cs .letter { background:#0D0D0D; border:1px solid #2B2618; border-left:4px solid #BF953F; border-radius:6px; padding:1.1rem 1.3rem; font-family:Georgia,"Times New Roman",serif; font-size:0.95rem; line-height:1.6; color:#E5E4E2; white-space:pre-wrap; margin:0.3rem 0 0.9rem; }
.cs .chartgrid { display:grid; gap:14px; margin:0.6rem 0 1rem; }
.cs .chartgrid.c2 { grid-template-columns:1fr 1fr; } .cs .chartgrid.c1 { grid-template-columns:1fr; }
.cs .chartgrid.c1 svg { max-width:620px; display:block; }
.cs .chart { background:#0E0E0E; border:1px solid #2B2618; border-radius:10px; padding:14px 16px 10px; }
.cs .chart .ct { font-weight:800; font-size:0.98rem; margin-bottom:8px; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .chart .cs-src { font-size:0.72rem; color:#8D9096; margin-top:6px; }
.cs .stats { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:0.6rem 0 1rem; }
.cs .stat { background:#0E0E0E; border:1px solid #2A2A2A; border-top:3px solid #BF953F; border-radius:10px; padding:14px; }
.cs .stat:nth-child(even) { border-top-color:#A7A9AE; }
.cs .stat .sv { font-size:2rem; font-weight:900; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat:nth-child(even) .sv { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat .sl { color:#E5E4E2; font-size:0.86rem; margin-top:2px; } .cs .stat .ss { color:#8D9096; font-size:0.7rem; margin-top:6px; }
@media (max-width:800px) { .cs .chartgrid.c2 { grid-template-columns:1fr; } .cs .stats { grid-template-columns:repeat(2,1fr); } }
.cs .btrack { background:#161616 !important; } .cs .bfill { background:linear-gradient(90deg,#8A6418,#BF953F,#FCF6BA) !important; } .cs .brow { color:#E5E4E2; }
.cs .orb.og { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; } .cs .orb.op { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; }
.cs .orb.rg { border-color:#BF953F !important; } .cs .orb.rp { border-color:#C8CACE !important; }
.cs .orbs { width:320px !important; height:230px !important; top:14px !important; right:28px !important; }
.cs .ag-flow { animation:agflow 1.2s linear infinite; }
@keyframes agflow { to { stroke-dashoffset:-18; } }
.cs .ag-orbit { transform-origin:160px 100px; animation:agspin 24s linear infinite; }
@keyframes agspin { to { transform:rotate(360deg); } }
.cs .ag-pulse { transform-origin:160px 100px; animation:agpulse 3s ease-in-out infinite; }
@keyframes agpulse { 0%,100% { opacity:.55; transform:scale(.92); } 50% { opacity:1; transform:scale(1.08); } }
.cs .ag-cap { text-align:center; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; font-weight:700; color:#C8CACE; margin-top:2px; }
"""
CSS = CSS + DARK.replace("{","{").replace("}","}")

def orb(x, y, d, cls, ring=False):
    s = "border:5px solid;background:transparent;" if ring else ""
    return f'<div class="orb {cls}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;{s}"></div>'

ORBS = ("<div class=\"orbs\">"
 '<svg viewBox="0 0 320 210" width="320" height="210" xmlns="http://www.w3.org/2000/svg">'
 '<defs>'
 '<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#AA771C"/><stop offset=".25" stop-color="#BF953F"/><stop offset=".5" stop-color="#FCF6BA"/><stop offset=".75" stop-color="#B38728"/><stop offset="1" stop-color="#FBF5B7"/></linearGradient>'
 '<linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#70737A"/><stop offset=".3" stop-color="#A7A9AE"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#8D9096"/><stop offset="1" stop-color="#F2F3F5"/></linearGradient>'
 '<radialGradient id="gGlow"><stop offset="0" stop-color="#FCF6BA" stop-opacity=".45"/><stop offset="1" stop-color="#BF953F" stop-opacity="0"/></radialGradient>'
 '</defs>'
 '<circle cx="160" cy="100" r="62" fill="url(#gGlow)" class="ag-pulse"/>'
 '<circle cx="160" cy="100" r="48" fill="none" stroke="url(#gP)" stroke-width="1" stroke-dasharray="2 6" class="ag-orbit"/>'
 + "".join(f'<line x1="160" y1="100" x2="{x}" y2="{y}" stroke="url(#gG)" stroke-width="1.6" stroke-dasharray="4 5" class="ag-flow"/>' for x,y in [(48,34),(272,34),(298,140),(160,188),(22,140)])
 + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#A7A9AE" stroke-opacity=".35" stroke-width="1"/>' for a,b,c,d in [(48,34),(272,34)] and [(48,34,272,34),(272,34,298,140),(298,140,160,188),(160,188,22,140),(22,140,48,34)])
 + "".join(f'<g><circle cx="{x}" cy="{y}" r="21" fill="url(#gP)" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7.6" font-weight="800" fill="#111" font-family="Inter,Arial,sans-serif" letter-spacing=".4">{t}</text></g>' for x,y,t in [(48,34,"MAP"),(272,34,"SOURCE"),(298,140,"SCREEN"),(160,188,"ENGAGE"),(22,140,"BRIEF")])
 + '<polygon points="160,68 188,84 188,116 160,132 132,116 132,84" fill="url(#gG)" stroke="#000" stroke-width="2"/>'
 '<text x="160" y="98" text-anchor="middle" font-size="9" font-weight="900" fill="#1A1200" font-family="Inter,Arial,sans-serif" letter-spacing=".6">HUMAN</text>'
 '<text x="160" y="110" text-anchor="middle" font-size="7" font-weight="700" fill="#1A1200" font-family="Inter,Arial,sans-serif">DECIDES</text>'
 '</svg>'
 '<div class="ag-cap">Human-led &middot; agent-powered</div>'
 "</div>")

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in rows)
    return f'<table class="t"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def cards(items, cls=""):
    tc = ["t-lilac", "t-coral", "t-mint", "t-ink"]
    return f'<div class="cards {cls}">' + "".join(
        f'<div class="card {tc[i % 4]}"><h4>{t}</h4><div>{b}</div></div>' for i, (t, b) in enumerate(items)) + "</div>"

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def note(t): return f'<div class="note">{t}</div>'
def p(t): return f"<p>{t}</p>"
def letter(label, t): return f'<div class="lbl">{label}</div><div class="letter">{t}</div>'
def code(label, t): return f'<div class="lbl">{label}</div><div class="code">{t}</div>'
def flow(steps): return '<div class="flow">' + '<span class="arr">→</span>'.join(f'<span class="step">{s}</span>' for s in steps) + "</div>"
def bars(rows): return '<div class="bars">' + "".join(
    f'<div class="brow"><div>{l}</div><div class="btrack"><div class="bfill" style="width:{w}%"></div></div><div><b>{v}</b></div></div>' for l, w, v in rows) + "</div>"

# ---------- charts (pure SVG, gold and platinum) ----------
_GDEF = ('<defs><linearGradient id="cg{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".45" stop-color="#BF953F"/><stop offset=".8" stop-color="#FCF6BA"/><stop offset="1" stop-color="#D9B45A"/></linearGradient>'
         '<linearGradient id="cp{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".5" stop-color="#A7A9AE"/><stop offset=".85" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8CACE"/></linearGradient>'
         '<linearGradient id="hg{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".6" stop-color="#BF953F"/><stop offset="1" stop-color="#FCF6BA"/></linearGradient>'
         '<linearGradient id="hp{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".6" stop-color="#A7A9AE"/><stop offset="1" stop-color="#F4F4F6"/></linearGradient></defs>')
_cid = [0]
def _n():
    _cid[0] += 1; return _cid[0]
_FONT = 'font-family="Inter,Arial,sans-serif"'

def chart(title, svg, source):
    return (f'<div class="chart"><div class="ct">{title}</div>{svg}'
            f'<div class="cs-src">Source: {source}</div></div>')

def charts(*items, cols=2):
    return f'<div class="chartgrid c{cols}">' + "".join(items) + "</div>"

def vbar(data, unit="", fmt="{:.2f}", dashed_last=False, w=520, h=260):
    n = _n(); pad_l, pad_b, pad_t = 20, 40, 30
    mx = max(v for _, v in data) * 1.15
    bw = (w - pad_l * 2) / len(data)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for g in range(1, 4):
        y = pad_t + (h - pad_t - pad_b) * g / 4
        out.append(f'<line x1="{pad_l}" y1="{y:.0f}" x2="{w-pad_l}" y2="{y:.0f}" stroke="#2A2A2A" stroke-width="1"/>')
    for i, (lab, v) in enumerate(data):
        bh = (h - pad_t - pad_b) * v / mx; x = pad_l + i * bw + bw * 0.18; y = h - pad_b - bh
        last = dashed_last and i == len(data) - 1
        fill = f'url(#cp{n})' if last else f'url(#cg{n})'
        dash = ' stroke="#F4F4F6" stroke-dasharray="5 4" stroke-width="1.5" fill-opacity=".55"' if last else ''
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw*0.64:.0f}" height="{bh:.0f}" rx="4" fill="{fill}"{dash}/>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{y-8:.0f}" text-anchor="middle" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{fmt.format(v)}</text>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{h-pad_b+20:.0f}" text-anchor="middle" font-size="12.5" fill="#B4B5B9" {_FONT}>{lab}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_l}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def hbar(data, suffix="", w=520, row=40, label_w=190):
    n = _n(); h = row * len(data) + 10; mx = max(v for _, v, *_ in data) * 1.08
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, d in enumerate(data):
        lab, v = d[0], d[1]; plat = len(d) > 2 and d[2]
        y = 6 + i * row; bw = (w - label_w - 60) * v / mx
        out.append(f'<text x="0" y="{y+row*0.55:.0f}" font-size="12.5" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{w-label_w-60}" height="{row-16}" rx="4" fill="#161616"/>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{bw:.0f}" height="{row-16}" rx="4" fill="url(#{"hp" if plat else "hg"}{n})"/>')
        out.append(f'<text x="{label_w+bw+8:.0f}" y="{y+row*0.6:.0f}" font-size="14" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}{suffix}</text>')
    return "".join(out) + "</svg>"

def growth_line(start_year, start_val, end_year, end_val, unit="$", suffix="bn", w=520, h=260):
    n = _n(); yrs = list(range(start_year, end_year + 1)); k = len(yrs) - 1
    r = (end_val / start_val) ** (1 / k)
    vals = [start_val * r ** i for i in range(k + 1)]
    pad_l, pad_r, pad_t, pad_b = 30, 30, 34, 36; mx = end_val * 1.12
    X = lambda i: pad_l + (w - pad_l - pad_r) * i / k
    Y = lambda v: h - pad_b - (h - pad_t - pad_b) * v / mx
    pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))
    area = f"{X(0):.0f},{h-pad_b} " + pts + f" {X(k):.0f},{h-pad_b}"
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n),
           f'<polygon points="{area}" fill="url(#cg{n})" fill-opacity=".22"/>',
           f'<polyline points="{pts}" fill="none" stroke="url(#hg{n})" stroke-width="3.5"/>']
    for i, v in enumerate(vals):
        out.append(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="4" fill="#FCF6BA"/>')
        out.append(f'<text x="{X(i):.0f}" y="{h-pad_b+20}" text-anchor="middle" font-size="12" fill="#B4B5B9" {_FONT}>{yrs[i]}</text>')
    for i in (0, k):
        out.append(f'<text x="{X(i):.0f}" y="{Y(vals[i])-12:.0f}" text-anchor="{'start' if i == 0 else 'end'}" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{vals[i]:.1f}{suffix}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_r}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def donut(parts, centre, sub, w=520, h=260):
    n = _n(); import math
    cx, cy, r, sw = 130, 130, 88, 34; tot = sum(v for _, v in parts); a = -math.pi / 2
    cols = [f"url(#cg{n})", f"url(#cp{n})", "#8A6418", "#70737A"]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, (lab, v) in enumerate(parts):
        b = a + 2 * math.pi * v / tot
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        big = 1 if b - a > math.pi else 0
        out.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{cols[i%4]}" stroke-width="{sw}"/>')
        ly = 80 + i * 56
        out.append(f'<rect x="270" y="{ly}" width="16" height="16" rx="3" fill="{cols[i%4]}"/>')
        out.append(f'<text x="296" y="{ly+13}" font-size="13" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<text x="296" y="{ly+34}" font-size="17" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}%</text>')
        a = b
    out.append(f'<text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="22" font-weight="900" fill="#F4F4F6" {_FONT}>{centre}</text>')
    out.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="11" fill="#B4B5B9" {_FONT}>{sub}</text>')
    return "".join(out) + "</svg>"


def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="sv">{v}</div><div class="sl">{l}</div><div class="ss">{s}</div></div>' for v, l, s in items) + "</div>"

BANNER = (
    '<div class="banner">' + ORBS +
    '<span class="tag">Prepared for Petroineos · Talent Acquisition Specialist</span><br>'
    '<span class="tag ctag">Back &amp; Middle Office hiring · Graduate &amp; Internship programmes · London, Charing Cross</span>'
    '<div class="btitle"><span class="pl">Talent acquisition and Early Careers</span> for an <span class="co">integrated energy trading business</span></div>'
    '<div class="bsub">How I would run end-to-end recruitment for IT, Finance, Legal, Risk Control and Integrative functions, take day-to-day ownership of the Graduate and Internship programmes, and keep Pinpoint accurate, from the first week of the maternity cover</div>'
    '<div class="by"><b>Adam Baig</b> · Talent Acquisition Specialist · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a> · <a href="https://github.com/SkynetAI-Labs">GitHub</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("10–15", "Live vacancies managed at once"), ("75%", "Fill rate across my searches"),
        ("90–95%", "Offers accepted"), ("~170", "People mobilised onto projects at short notice")]) + "</div>"

S = []

S.append(("Executive summary", p("This plan shows how I would step into the maternity cover and keep recruitment moving across Petroineos Trading Limited and PetroChina International London: partnering with Back and Middle Office hiring managers, sourcing directly rather than relying on agencies, owning the Graduate and Internship programmes day to day, and keeping every vacancy and candidate accurate in Pinpoint.")
 + cards([
    ("The opportunity", "A busy, internationally connected trading business that hires specialist Back and Middle Office talent and brings in graduates and interns every year."),
    ("The challenge", "Specialist IT, Finance, Legal and Risk Control people are in demand across trading houses and banks, while graduate applications are at record levels and need careful, fair handling."),
    ("The plan", "Clear intake and the right approach for every vacancy, direct sourcing pipelines for recurring roles, a well-run Early Careers calendar, and data that helps the team make better decisions."),
 ])
 + stats([
    ("Week 1", "Handover complete", "Every live vacancy, campaign and early-careers contact reviewed with the Lead Resourcing Partner"),
    ("48 hrs", "Intake to plan", "Agreed approach, advert or sourcing plan for each new vacancy"),
    ("24 hrs", "Feedback turnaround", "Chased after every interview stage"),
    ("100%", "Pinpoint accuracy", "Every stage, note and decision recorded the same day"),
 ])))

S.append(("The role and how this plan responds", p("The eight key responsibilities in the job description, and where each one is covered.")
 + table(["Your responsibility", "How I would deliver it", "Section"], [
    ["Partner with Back and Middle Office hiring managers on requirements and strategy", "Structured intake and a clear recommendation on the best route to hire", "06, 07"],
    ["Own the end-to-end lifecycle, from approvals to pre-employment", "A documented process from vacancy approval and job description to offer and checks", "09, 10"],
    ["Source directly through LinkedIn, careers sites and other channels", "Direct sourcing plan and pipelines for specialist and recurring roles", "08"],
    ["Screen, interview and give objective recommendations and market insight", "Scorecards, competency interviews and written recommendations", "09"],
    ["Manage vacancies and candidates accurately in Pinpoint", "Same-day updates and a simple weekly report", "15"],
    ["Own Graduate and Internship recruitment and programme coordination", "Annual calendar, attraction, assessment, onboarding, placements and rotations", "11–14"],
    ["Build strong relationships with candidates, managers and HR partners", "Agreed service levels and regular updates", "07, 16"],
    ["Use data to improve sourcing, process and candidate experience", "Funnel and source data reviewed monthly, with one improvement at a time", "15, 17"],
 ])))

S.append(("Who Petroineos and PetroChina International London are", p("Petroineos Trading Limited was established in 2011 as a joint venture between PetroChina International (London), the international trading arm of PetroChina, and INEOS. It combines PetroChina's global trading and supply reach with INEOS's refining, manufacturing and energy expertise. Trading is carried out by three divisions: Crude, Refined Products and Low Carbon Solutions.")
 + cards([
    ("Global reach", "PetroChina International is part of PetroChina Company Limited, the listed arm of CNPC, and operates across trading hubs including London, Singapore and Houston."),
    ("Low Carbon Solutions", "The London business trades LNG, Gas, Power, Emissions, Renewable Certificates, Bio-fuels and Metals alongside Crude and Refined Products."),
    ("Refining changes", "Petroineos ended crude processing at Grangemouth in April 2025 and invested £50 million in an import and distribution terminal, while its Lavera refinery in the south of France continues to operate."),
    ("London base", "Teams at The Adelphi Building, 1-11 John Adam Street, Charing Cross, across Trading, Analysis, Shipping, Operations, Risk, Finance, IT, Legal and corporate functions."),
 ], "two")
 + note("What this means for hiring: a lean, high-performing London team where every Back and Middle Office hire supports the trading floor directly, so speed, quality and discretion all matter.")))

S.append(("The hiring landscape", p("Two very different markets sit in one role: specialist professionals who are rarely looking, and graduates and interns who apply in very large numbers.")
 + charts(
    chart("Applications per graduate vacancy (UK)", vbar([("2002/03", 38), ("2022/23", 86), ("2024/25", 140), ("London 2025/26", 172)], fmt="{:.0f}", dashed_last=True), "Institute of Student Employers, Student Recruitment Surveys 2025 and 2026"),
    chart("Graduate hiring outlook (ISE members)", vbar([("2024/25", -8), ("2025/26", 4), ("2026/27 forecast", 7)], fmt="{:+.0f}%", dashed_last=True) if False else hbar([("2025/26 hiring growth", 4), ("2026/27 forecast", 7, True)], suffix="%", label_w=200), "ISE Student Recruitment Survey 2026"))
 + cards([
    ("Record competition", "ISE members now receive around 141 applications per graduate role, and 172 in London. Internship applications rose 27% in 2025-26."),
    ("Petroineos is no exception", "The 2026 Commercial Graduate Programme closed early because of the number of applications received."),
    ("Specialists are scarce", "Experienced IT, Finance, Legal and Risk Control people in commodities are courted by trading houses, energy majors and banks, so direct sourcing and a fast process win."),
 ])))

S.append(("Back and Middle Office hiring map", p("The functions in scope, what good looks like, and where strong candidates usually sit today. Indicative and always agreed with each hiring manager.")
 + table(["Function", "Typical roles", "Signals I look for", "Where talent sits"], [
    ["IT", "Application support, ETRM and trading systems, infrastructure, cyber security, data", "Support of trading systems, calm under pressure, strong business partnering", "Trading houses, energy majors' trading arms, banks, ETRM vendors"],
    ["Finance", "Product control, financial control, settlements, treasury, tax", "Commodities or derivatives exposure, controls mindset, month-end discipline", "Trading houses, energy utilities, banks, Big Four"],
    ["Legal and Compliance", "Commercial lawyers, contracts, compliance, KYC", "Trading contracts experience, regulatory awareness, clear judgement", "Trading houses, energy companies, law firms"],
    ["Risk Control", "Market risk, credit risk, operational risk", "Commodity risk metrics, independence, clear reporting to traders", "Trading houses, banks, energy majors"],
    ["Integrative functions", "Operations, shipping support, HR, procurement, administration", "Organisation, accuracy and service to busy commercial teams", "Energy and shipping businesses, professional services"],
 ])
 + table(["Talent source group", "Example organisations", "Approach"], [
    ["Commodity trading houses", "Vitol, Trafigura, Gunvor, Mercuria, Glencore", "Discreet, research-led direct approaches; lead with scope and team"],
    ["Energy majors' trading arms", "BP, Shell, TotalEnergies, Equinor", "Strong process and controls experience; check appetite for a leaner business"],
    ["Utilities and power traders", "Centrica, Uniper, RWE Supply &amp; Trading", "Good fit for Low Carbon Solutions support roles"],
    ["Banks and professional services", "Commodities desks, Big Four advisory", "Strong technical skills; test appetite for physical trading"],
 ])
 + note("Every approach is checked against Petroineos's own rules on approaching other organisations, and handled with full confidentiality.")))

S.append(("Intake and route to hire", p("Every vacancy starts with a short, structured intake so the hiring manager and I agree what good looks like before anything goes live.")
 + table(["Intake topic", "What we agree"], [
    ["Purpose", "Why the role exists, what success looks like at 6 and 12 months"],
    ["Must-haves", "Two or three essentials, separated from nice-to-haves"],
    ["Market reality", "Salary, availability and competition, backed by data"],
    ["Process", "Interview stages, panel, timings and decision owner"],
    ["Diversity", "How we will build a broad, fair shortlist"],
 ])
 + table(["Recommended route to hire", "When I would use it"], [
    ["Careers site and LinkedIn advert", "Roles with a healthy market and clear transferable skills"],
    ["Direct sourcing", "Specialist or senior roles where the best people are not looking"],
    ["Internal moves and referrals", "Where existing people or networks can fill the role quickly"],
    ["Agency (only by exception)", "Rare, urgent or confidential roles, agreed with the Lead Resourcing Partner"],
 ])
 + note("Constructive challenge: if a brief or salary will not attract the right people, I bring market evidence and a recommendation, not just an opinion.")))

S.append(("Partnering and advising hiring managers", p("Beyond intake, I would act as a day-to-day talent partner to each hiring manager: keeping them informed, giving honest advice and making the process easy for busy teams on and around the trading floor.")
 + table(["Rhythm", "What I do with each hiring manager"], [
    ["Daily", "Quick updates on new applicants, interviews booked and anything that needs a decision"],
    ["Weekly", "Short pipeline review: candidates by stage, feedback outstanding, risks and next steps"],
    ["After every interview", "Feedback gathered within 24 hours and shared with candidates promptly"],
    ["Monthly", "Market update on salaries, availability and competitor hiring for their function"],
 ])
 + table(["Where I advise", "Example"], [
    ["Role design", "Whether a role should be pitched at analyst or manager level, based on the talent market"],
    ["Salary and offers", "Benchmarks against trading houses, energy majors and banks so offers land first time"],
    ["Interview process", "Fewer, better-structured stages, with clear scorecards and a named decision owner"],
    ["Candidate selection", "An objective view of each finalist's strengths and risks, not just a CV forward"],
    ["Speed", "Where delays are losing good candidates, and how to fix them"],
 ])
 + cards([
    ("Constructive challenge", "If a brief is too narrow or a salary will not attract the right people, I say so early, with market evidence and a practical alternative."),
    ("Trusted partner", "I have been a long-term hiring partner to senior managers at organisations such as Siemens, GE Power and BP, and I bring the same approach in-house."),
    ("Working with HR", "I keep HR Business Partners and the Lead Resourcing Partner informed, so hiring decisions fit wider workforce plans."),
    ("Easy to work with", "Clear updates, no surprises and a process that respects hiring managers' time."),
 ], "two")))

S.append(("Direct sourcing plan", flow(["Map the market", "Build target lists", "Approach personally", "Screen", "Shortlist", "Nurture for next time"])
 + table(["Channel", "How I would use it"], [
    ["LinkedIn Recruiter", "Boolean searches and saved projects by function; personal, specific messages"],
    ["Petroineos careers site and job boards", "Clear, inclusive adverts written with the hiring manager"],
    ["Talent pools for recurring roles", "Ready-made pipelines for roles that come up again, such as settlements, risk and IT support"],
    ["Events and networking", "Industry and professional events, university and society events for Early Careers"],
    ["Referrals and alumni", "Employee referrals and former colleagues who know the business"],
    ["Online databases", "Previous applicants and silver medallists already in Pinpoint"],
 ])
 + charts(chart("Target share of hires by source (plan)", hbar([("Direct sourcing", 40), ("Careers site and adverts", 30, True), ("Referrals and internal", 25), ("Agency by exception", 5, True)], suffix="%", label_w=200), "Planning assumption; reviewed against Pinpoint source data"), cols=1)))

S.append(("Screening, interviewing and recommendations", p("A fair, consistent process that helps hiring managers decide faster and gives every candidate a good experience.")
 + table(["Stage", "What I do"], [
    ["Screening call", "Motivation, core skills against the scorecard, salary, notice and right to work"],
    ["Competency interview", "Structured questions linked to the scorecard, scored the same way for everyone"],
    ["Hiring manager interviews", "Candidates briefed in advance; managers given the scorecard and question guide"],
    ["Written recommendation", "Clear view on each finalist with strengths, risks and market context"],
 ])
 + note("Objective, not opinion: scorecards are agreed at intake, so recommendations are based on evidence and everyone is assessed against the same standard.")))

S.append(("Offers and pre-employment", flow(["Verbal offer", "Written offer", "Acceptance", "References", "Checks", "Onboarding", "Day one"])
 + cards([
    ("Closing well", "Motivation and expectations tested from the first call, so offers land and counter-offers are handled early. 90–95% of my offers have been accepted."),
    ("Pre-employment", "References, right to work and any role-specific checks completed promptly and tracked in Pinpoint, so start dates are protected."),
    ("Keep in touch", "Regular contact during notice periods, with the hiring manager and HR Business Partner kept updated."),
    ("Smooth start", "Onboarding details shared early so new joiners arrive ready on day one."),
 ], "two")))

S.append(("Early Careers annual calendar", p("The Commercial Graduate Programme runs for 24 months with at least four rotations. Applications open in September, and summer internships open in April. I would run the calendar like a project, with clear owners and dates.")
 + table(["When", "Graduate Programme", "Summer Internships"], [
    ["September", "Applications open; attraction campaign live", "Review last summer's feedback and conversions"],
    ["October to December", "Screening, online assessments and first interviews", "Plan projects and host teams with the business"],
    ["January", "Applications close; assessment centres", "Agree intern numbers and teams"],
    ["February", "Graduate Panel decisions; offers made", "Prepare adverts and assessment"],
    ["April to June", "Keep-warm contact with offer holders", "Applications open, assessment and offers"],
    ["Summer", "Pre-employment checks and onboarding plans", "8–12 week internships run; mid-point and final reviews"],
    ["Autumn", "New graduates join; first rotation starts", "Strong interns invited to the next graduate campaign"],
 ])
 + note("Built around the dates Petroineos already publishes. The 2026 graduate campaign closed early because of demand, so the plan aims to screen fairly and fast from the first week.")))

S.append(("Graduate and intern attraction", cards([
    ("Targeted universities", "Focus on courses that feed trading and its support functions: economics, finance, maths, engineering, computer science, law and data."),
    ("Platforms that work", "Bright Network and Targetjobs listings, university careers services and LinkedIn, with clear information about rotations and the business."),
    ("Societies and events", "Finance, energy, trading and women-in-business societies, plus insight sessions with current graduates."),
    ("Broad and fair reach", "A wide spread of universities and backgrounds, with adverts written in plain, inclusive language."),
 ], "two")
 + note("The most persuasive voices are current graduates and interns, so I would involve them in events and campus content.")))

S.append(("Assessment and selection at volume", p("With well over a hundred applications per graduate role, the process has to be fast, fair and robust.")
 + flow(["Application", "Online assessment", "Video or phone interview", "Assessment centre", "Graduate Panel", "Offer"])
 + table(["Stage", "Design point"], [
    ["Application screening", "Clear minimum criteria applied the same way to everyone"],
    ["Online assessment", "Numerical and reasoning tests that reflect real trading-support work"],
    ["Interview", "Structured questions on motivation, teamwork and commercial curiosity"],
    ["Assessment centre", "Group exercise, case study and interviews with business assessors"],
    ["Fairness and integrity", "Assessor briefing, consistent scoring and checks for AI-written or copied answers"],
 ])
 + note("Results from each stage are tracked in Pinpoint, so we can see which steps predict success and where good candidates drop out.")))

S.append(("Placements, rotations and programme coordination", table(["Area", "What I would coordinate"], [
    ["Rotation planning", "At least four rotations per graduate, agreed with Trading, Analysis, Operations, Risk Control, Shipping and Trading Capability"],
    ["Mentors and buddies", "Every graduate matched with a mentor; interns given a buddy from day one"],
    ["Check-ins", "Regular one-to-ones and rotation reviews with line managers and HR Business Partners"],
    ["Intern projects", "Real projects with commercial value, agreed before interns arrive"],
    ["Development", "Training plans, networking sessions and senior speaker events"],
    ["Intern to graduate", "Strong interns tracked and invited to apply for the next graduate intake"],
 ])
 + note("Early Careers coordination is like any large project: a clear calendar, named owners, regular updates and no surprises for the business.")))

S.append(("Pinpoint and recruitment data", p("Accurate data builds trust with the business and helps the team make better decisions.")
 + bars([("Applications", 100, "100"), ("Screened", 45, "45"), ("Interviewed", 15, "15"),
         ("Final stage", 6, "6"), ("Offers", 2, "2"), ("Hires", 1.6, "1–2")])
 + table(["Weekly", "Monthly"], [
    ["Live vacancies, stage and next step", "Time to hire and time in each stage"],
    ["Interviews booked and feedback outstanding", "Source of hire and cost per hire"],
    ["Early Careers campaign progress", "Offer acceptance and candidate feedback"],
 ])
 + note("Experience with Bullhorn and Greenhouse means I can pick up Pinpoint quickly. Every stage, note and decision is recorded on the same day.")))

S.append(("Candidate experience", cards([
    ("Clear and timely", "Every candidate knows the process, the timings and the next step, and hears back within agreed times."),
    ("Prepared", "Candidates are briefed before each interview so they can show their best."),
    ("Respectful outcomes", "Unsuccessful candidates are told promptly, with feedback where possible."),
    ("Measured", "Short candidate surveys after key stages, reviewed monthly."),
 ], "two")))

S.append(("Continuous improvement and market insight", table(["Improvement", "Why it helps"], [
    ["Recurring-role talent pools", "Faster hiring for roles that come up again"],
    ["Interview guides by function", "Consistent, fair assessment and better hiring manager confidence"],
    ["Salary and market snapshots", "Better decisions on offers and briefs"],
    ["Early Careers feedback loop", "Each campaign improves on the last"],
 ])
 + note("One improvement at a time, agreed with the Lead Resourcing Partner, measured and then kept or changed.")))

S.append(("PeachBox.: applied AI in recruitment", '<div class="pb">' + p("<b>PeachBox.</b> is the AI recruitment platform I designed and built. It turns a plain-English brief into a ranked shortlist, explains why each person matches, and drafts outreach that I approve before anything is sent.")
 + ul(["Brief to ranked shortlist with a \"why this match\" panel",
       "Outreach drafts personalised from each profile, recruiter in control",
       "Six-stage pipeline with conversion by stage and source",
       "UK GDPR consent records built in"])
 + p('Watch the demo: <a href="https://peachbox-demo.streamlit.app">peachbox-demo.streamlit.app</a>') + "</div>"
 + note("At Petroineos I would only use the company's approved tools and data rules. AI can speed up research and drafting; every decision and message is checked by me.")))

S.append(("First 90 days", table(["When", "What I deliver"], [
    ["Week 1", "Handover with the Lead Resourcing Partner; review every live vacancy, campaign and contact in Pinpoint"],
    ["Weeks 2–4", "Intake refreshed with each hiring manager; sourcing live on priority roles; Early Careers calendar confirmed"],
    ["Month 2", "First shortlists and offers; talent pools started for recurring roles; first monthly report"],
    ["Month 3", "Early Careers campaign milestones on track; one process improvement agreed and live"],
 ])))

S.append(("Summary of fit", cards([
    ("End-to-end recruitment", "Owned every search from intake to start, managing 10–15 live vacancies at once with a 75% fill rate."),
    ("Direct sourcing", "Have always found my own candidates through LinkedIn Recruiter, headhunting, referrals and talent mapping."),
    ("Early Careers", "Hired graduates and trainees throughout my career, and organised assessment and interview days."),
    ("Energy and oil and gas", "Recruited for energy, oil and gas and LNG organisations including BP, Inpex, Siemens and GE, including IT, procurement, contracts and operations roles."),
    ("Coordination at scale", "Mobilised around 170 people onto international projects at short notice, managing interviews, offers and onboarding."),
    ("Stakeholders and ATS", "Trusted partner to senior hiring managers, confident to challenge with data, and hands-on with Bullhorn and Greenhouse."),
], "two")))

def nav():
    return '<div class="nav">' + "".join(
        f'<a href="#s{i+1}" class="c-{COLS[i % 4]}">{i+1:02d} {t}</a>' for i, (t, _) in enumerate(S)) + "</div>"

def block(i):
    t, body = S[i]
    return (f'<div class="block" id="s{i+1}"><div class="bh c-{COLS[i % 4]}">'
            f'<small>SECTION {i+1:02d}</small>{t}</div><div class="bb">{body}</div></div>')

FOOTER = ('<div class="footer">Prepared by Adam Baig for Petroineos Trading Limited and PetroChina International London (Talent Acquisition Specialist) · London, UK · Built on public information only · '
          '<a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>')

def full_html():
    return BANNER + KPIS + nav() + "".join(block(i) for i in range(len(S))) + FOOTER
