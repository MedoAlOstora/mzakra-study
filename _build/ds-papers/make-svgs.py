#!/usr/bin/env python3
"""Draw the two printed figures of the Discrete Structure 2025/2026 papers as clean SVG.

Both papers print the same weighted graph for the Prim/Kruskal question, so one
figure serves both. The 2025 paper prints a second graph for the A*/greedy
question together with its heuristic table; that figure carries both.

The shapes carry exactly what the papers print: the vertices, the edges, the
weights and the arrow directions. Nothing is added and nothing is dropped.
"""
import os

SITE = '/tmp/site'
OUT = os.path.join(SITE, 'assets/papers')


def node(x, y, label, r=20):
    return ('<circle cx="%d" cy="%d" r="%d" fill="#3a3f4b" stroke="#20242c" stroke-width="1.5"/>'
            '<text x="%d" y="%d" text-anchor="middle" dominant-baseline="central" '
            'font-family="Georgia, serif" font-size="17" font-weight="700" fill="#ffffff">%s</text>'
            % (x, y, r, x, y + 1, label))


def edge(x1, y1, x2, y2, w, label, dx=0, dy=0, arrow=False):
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    # stop the line at the circle border so the head does not hide inside the node
    pad = 21
    sx, sy = x1 + pad * math.cos(ang), y1 + pad * math.sin(ang)
    ex, ey = x2 - pad * math.cos(ang), y2 - pad * math.sin(ang)
    out = ['<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#20242c" stroke-width="2"'
           '%s/>' % (sx, sy, ex, ey, ' marker-end="url(#ah)"' if arrow else '')]
    mx, my = (sx + ex) / 2 + dx, (sy + ey) / 2 + dy
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="central" '
               'font-family="Georgia, serif" font-size="15" fill="#20242c">%s</text>' % (mx, my, label))
    return ''.join(out)


def svg(w, h, body, title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
            'role="img" aria-label="%s">'
            '<title>%s</title>'
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#20242c"/></marker></defs>'
            '<rect x="0" y="0" width="%d" height="%d" fill="#ffffff"/>%s</svg>'
            % (w, h, w, h, title, title, w, h, body))


def mst_svg():
    P = {'a': (60, 160), 'b': (210, 70), 'c': (210, 250),
         'd': (400, 70), 'e': (400, 250), 'f': (550, 160)}
    E = [('a', 'b', '2', 0, 0), ('a', 'c', '3', 0, 0), ('b', 'c', '5', 0, 0),
         ('b', 'd', '3', 0, 0), ('b', 'e', '4', 0, 0), ('c', 'e', '4', 0, 0),
         ('d', 'e', '2', 0, 0), ('d', 'f', '3', 0, 0), ('e', 'f', '5', 0, 0)]
    body = ''.join(edge(P[u][0], P[u][1], P[v][0], P[v][1], w, w, dx, dy) for u, v, w, dx, dy in E)
    body += ''.join(node(x, y, n) for n, (x, y) in P.items())
    return svg(610, 320, body, 'weighted graph for Prim and Kruskal')


def astar_svg():
    P = {'A': (300, 40), 'B': (150, 130), 'C': (450, 130), 'D': (60, 220),
         'E': (215, 220), 'F': (350, 220), 'G': (500, 220), 'H': (300, 310)}
    E = [('A', 'B', '1', -12, -6), ('A', 'C', '2', 12, -6), ('A', 'H', '7', 14, -40),
         ('B', 'D', '4', -12, 0), ('B', 'E', '6', 10, 0), ('D', 'E', '7', 0, 14),
         ('C', 'F', '3', -12, 0), ('C', 'G', '2', 12, 0),
         ('F', 'H', '1', -20, -18), ('G', 'H', '2', 14, 8)]
    body = ''.join(edge(P[u][0], P[u][1], P[v][0], P[v][1], w, w, dx, dy, arrow=True)
                   for u, v, w, dx, dy in E)
    body += ''.join(node(x, y, n) for n, (x, y) in P.items())
    # the heuristic table printed beside the graph
    h = {'A': 5, 'B': 3, 'C': 4, 'D': 2, 'E': 6, 'F': 3, 'G': 1, 'H': 0}
    x0, y0 = 580, 60
    body += '<rect x="%d" y="%d" width="170" height="220" fill="#ffffff" stroke="#20242c" stroke-width="1.5"/>' % (x0, y0)
    body += ('<rect x="%d" y="%d" width="170" height="30" fill="#3a3f4b"/>'
             '<text x="%d" y="%d" text-anchor="middle" dominant-baseline="central" font-family="Georgia, serif" '
             'font-size="14" font-weight="700" fill="#ffffff">NODES   HEURISTICS</text>'
             % (x0, y0, x0 + 85, y0 + 15))
    for i, (n, v) in enumerate(h.items()):
        yy = y0 + 30 + 22 * i + 11
        body += ('<text x="%d" y="%d" font-family="Georgia, serif" font-size="14" fill="#20242c">%s</text>'
                 '<text x="%d" y="%d" text-anchor="end" font-family="Georgia, serif" font-size="14" '
                 'fill="#20242c">%d</text>' % (x0 + 45, yy, n, x0 + 140, yy, v))
    return svg(770, 350, body, 'graph with heuristic table for A* and greedy search')


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (('ds-mst.svg', mst_svg), ('ds-2025-astar.svg', astar_svg)):
        p = os.path.join(OUT, name)
        open(p, 'w', encoding='utf-8').write(fn())
        print('wrote', p, os.path.getsize(p), 'bytes')


if __name__ == '__main__':
    main()
