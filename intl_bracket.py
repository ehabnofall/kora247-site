from clubs import tl as _tl
# Bracket ("map") renderer for knockout rounds. Exec'd by intl.py (shares E).
BRK_CSS = '''<style>
.brk-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;background:#141417;border:1px solid #26262b;border-radius:16px;padding:16px 8px}
.brk{display:flex;align-items:stretch;min-width:max-content;direction:rtl}
.brk-col{display:flex;flex-direction:column;width:178px}
.brk-head{height:26px;text-align:center;color:#ff7a7a;font-weight:900;font-size:13px;white-space:nowrap}
.brk-body{flex:1;display:flex;flex-direction:column}
.brk-pair{flex:1;display:flex;flex-direction:column;position:relative}
.brk-slot{flex:1;display:flex;align-items:center;position:relative;padding:5px 0}
.brk-box{width:100%;background:#1f1f24;border:1px solid #33333a;border-radius:10px;overflow:hidden;font-size:13px}
.brk-row{display:flex;align-items:center;justify-content:space-between;gap:6px;padding:6px 9px;color:#bdbdbd}
.brk-row+.brk-row{border-top:1px solid #2c2c32}
.brk-row.w{color:#fff;font-weight:900;background:rgba(74,222,128,.08)}
.brk-row .n{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.brk-row .s{flex:0 0 auto;font-weight:900;direction:ltr}
.brk-row .p{color:#4ade80;font-size:11px;font-weight:800;margin-inline-start:3px}
.brk-empty .brk-box{visibility:hidden}
/* side A (right side, lines go left) */
.sa .brk-slot{padding-left:14px}
.sa .brk-col:not(.outer) .brk-slot{padding-right:14px}
.sa .brk-slot:not(.brk-empty)::after{content:"";position:absolute;left:0;top:50%;width:14px;border-top:2px solid #4a4a52}
.sa .brk-col:not(.outer) .brk-slot:not(.brk-empty)::before{content:"";position:absolute;right:0;top:50%;width:14px;border-top:2px solid #4a4a52}
.sa .brk-pair.both::before{content:"";position:absolute;left:0;top:25%;bottom:25%;border-left:2px solid #4a4a52}
/* side B (left side, lines go right) */
.sb .brk-slot{padding-right:14px}
.sb .brk-col:not(.outer) .brk-slot{padding-left:14px}
.sb .brk-slot:not(.brk-empty)::after{content:"";position:absolute;right:0;top:50%;width:14px;border-top:2px solid #4a4a52}
.sb .brk-col:not(.outer) .brk-slot:not(.brk-empty)::before{content:"";position:absolute;left:0;top:50%;width:14px;border-top:2px solid #4a4a52}
.sb .brk-pair.both::before{content:"";position:absolute;right:0;top:25%;bottom:25%;border-right:2px solid #4a4a52}
.brk-side{display:flex}
.brk-final{display:flex;flex-direction:column;width:200px;padding:0 10px}
.brk-final .brk-body{justify-content:center}
.brk-final .brk-box{border:2px solid #d90f0f;box-shadow:0 0 18px rgba(217,15,15,.35)}
.brk-champ{text-align:center;margin-top:10px;font-weight:900;color:#facc15;font-size:15px}
</style>'''

def brk_box(node):
    if not node:
        return '<div class="brk-box"></div>'
    rows = ''
    for name, sc, win, pen in node['rows']:
        p = f'<span class="p">ر.ت {pen}</span>' if pen != '' else ''
        rows += f'<div class="brk-row{" w" if win else ""}"><span class="n">{_tl(name, 18, E)}</span><span class="s">{E(sc)}{p}</span></div>'
    return f'<div class="brk-box" title="{E(node.get("tip", ""))}">{rows}</div>'

def _levels(root, depth):
    lv = [[root]]
    for _ in range(depth - 1):
        nxt = []
        for n in lv[-1]:
            ch = (n or {}).get('kids') or [None, None]
            nxt += [ch[0], ch[1]]
        lv.append(nxt)
    return lv  # lv[0] innermost

def _depth(n):
    if not n: return 0
    return 1 + max(_depth(k) for k in (n.get('kids') or [None, None]))

def _side(root, depth, cls, heads):
    lv = _levels(root, depth)
    cols = []
    for i, slots in enumerate(lv):
        pairs = []
        if i == 0:
            pairs.append(f'<div class="brk-pair"><div class="brk-slot{"" if slots[0] else " brk-empty"}">{brk_box(slots[0])}</div></div>')
        else:
            for a, b in zip(slots[0::2], slots[1::2]):
                both = ' both' if a and b else ''
                pairs.append(f'<div class="brk-pair{both}">'
                             f'<div class="brk-slot{"" if a else " brk-empty"}">{brk_box(a)}</div>'
                             f'<div class="brk-slot{"" if b else " brk-empty"}">{brk_box(b)}</div></div>')
        outer = ' outer' if i == len(lv) - 1 else ''
        cols.append(f'<div class="brk-col{outer}"><div class="brk-head">{E(heads[i])}</div><div class="brk-body">{"".join(pairs)}</div></div>')
    # side A sits on the right: in RTL the first child is rightmost -> outermost first
    order = list(reversed(cols)) if cls == 'sa' else cols
    return f'<div class="brk-side {cls}">{"".join(order)}</div>'

def bracket(final, heads, champion):
    """final: node with kids [homeSideRoot, awaySideRoot]; heads: round names innermost-first (semis, quarters...)."""
    a, b = (final.get('kids') or [None, None])
    d = max(_depth(a), _depth(b))
    sa = _side(a, d, 'sa', heads) if (d and a) else ''
    sb = _side(b, d, 'sb', heads) if (d and b) else ''
    fin = (f'<div class="brk-final"><div class="brk-head">النهائي</div><div class="brk-body">{brk_box(final)}'
           f'<div class="brk-champ">🏆 {E(champion)}</div></div></div>')
    js = ('<script>(function(){document.querySelectorAll(".brk-wrap").forEach(function(w){var f=w.querySelector(".brk-final");if(!f)return;'
          'var wr=w.getBoundingClientRect(),fr=f.getBoundingClientRect();w.scrollLeft+=(fr.left+fr.width/2)-(wr.left+wr.width/2);});})();</script>')
    hint = '<div style="color: #8a8a8a; font-size: 13px; font-weight: 700; margin-bottom: 6px">↔ اسحب يمينًا ويسارًا لمشاهدة كل الأدوار</div>'
    return BRK_CSS + hint + f'<div class="brk-wrap"><div class="brk">{sa}{fin}{sb}</div></div>' + js

def tree_from(matches, root_idx, used=None):
    """matches: list (chronological) of dict(t1,t2,winner,rows,tip). Feeder of team T = latest earlier match T won."""
    used = used if used is not None else set()
    m = matches[root_idx]; used.add(root_idx)
    kids = []
    for t in (m['t1'], m['t2']):
        j = next((j for j in range(root_idx - 1, -1, -1) if j not in used and matches[j]['winner'] == t), None)
        kids.append(tree_from(matches, j, used) if j is not None else None)
    node = dict(m); node['kids'] = kids if any(kids) else None
    return node
