#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Draw the three figures of the 2027 Discrete Structures paper.

Same look as the other paper figures in assets/papers: white card, dark
outlined nodes with white letters, Georgia for letters and numbers.
"""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'papers')
R = 20
STROKE = "#20242c"
NODE = "#3a3f4b"
FONT = "Georgia, serif"


def head(w, h, label, title):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
        'role="img" aria-label="%s"><title>%s</title>'
        '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker></defs>'
        '<rect x="0" y="0" width="%d" height="%d" fill="#ffffff"/>' % (w, h, w, h, label, title, STROKE, w, h)
    )


def node(x, y, name):
    return ('<circle cx="%s" cy="%s" r="%d" fill="%s" stroke="%s" stroke-width="1.5"/>'
            '<text x="%s" y="%s" text-anchor="middle" dominant-baseline="central" '
            'font-family="%s" font-size="17" font-weight="700" fill="#ffffff">%s</text>'
            % (x, y, R, NODE, STROKE, x, y + 1, FONT, name))


def edge(a, b, w, directed=False, lx=None, ly=None, dash=False):
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    sx, sy = x1 + ux * R, y1 + uy * R
    ex, ey = x2 - ux * R, y2 - uy * R
    if lx is None:
        lx, ly = (sx + ex) / 2, (sy + ey) / 2
    out = ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"%s%s/>'
           % (sx, sy, ex, ey, STROKE,
              ' marker-end="url(#ah)"' if directed else '',
              ' stroke-dasharray="6 5"' if dash else ''))
    out += ('<text x="%.1f" y="%.1f" text-anchor="middle" dominant-baseline="central" '
            'font-family="%s" font-size="15" fill="%s">%s</text>' % (lx, ly, FONT, STROKE, w))
    return out


def write(name, svg):
    p = os.path.join(OUT, name)
    open(p, 'w', encoding='utf-8').write(svg)
    print('wrote', name, len(svg), 'bytes')


# --- Figure 1: directed graph for Dijkstra -------------------------------
P = {'A': (60, 160), 'B': (210, 70), 'C': (210, 250),
     'D': (400, 70), 'E': (400, 250), 'F': (550, 160)}

svg = head(610, 320, 'directed weighted graph for Dijkstra, vertices A to F',
           'directed weighted graph for Dijkstra')
# edges with hand-placed labels, as on the printed paper
svg += edge(P['A'], P['B'], 4, True, 128, 100)      # A -> B  4
svg += edge(P['A'], P['C'], 2, True, 128, 220)      # A -> C  2
svg += edge(P['C'], P['B'], 1, True, 228, 160)      # C -> B  1
svg += edge(P['B'], P['D'], 5, True, 305, 56)       # B -> D  5
svg += edge(P['C'], P['D'], 8, True, 300, 172)      # C -> D  8
svg += edge(P['C'], P['E'], 10, True, 305, 264)     # C -> E 10
svg += edge(P['D'], P['E'], 2, True, 414, 160)      # D -> E  2
svg += edge(P['D'], P['F'], 6, True, 488, 96)       # D -> F  6
svg += edge(P['E'], P['F'], 2, True, 488, 224)      # E -> F  2
for k, (x, y) in P.items():
    svg += node(x, y, k)
write('ds-2027-fig1.svg', svg + '</svg>')

# --- Figure 2: undirected weighted graph for Prim and Kruskal ------------
svg = head(610, 320, 'undirected weighted graph for Prim and Kruskal',
           'undirected weighted graph for Prim and Kruskal')
svg += edge(P['A'], P['B'], 4, False, 128, 100)     # A-B  4
svg += edge(P['A'], P['C'], 2, False, 128, 220)     # A-C  2
svg += edge(P['B'], P['C'], 5, False, 228, 160)     # B-C  5
svg += edge(P['B'], P['D'], 10, False, 305, 56)     # B-D 10
svg += edge(P['C'], P['E'], 3, False, 305, 236)     # C-E  3
svg += edge(P['D'], P['E'], 6, False, 414, 160)     # D-E  6
svg += edge(P['D'], P['F'], 11, False, 488, 96)     # D-F 11
svg += edge(P['E'], P['F'], 8, False, 488, 224)     # E-F  8
for k, (x, y) in P.items():
    svg += node(x, y, k)
write('ds-2027-fig2.svg', svg + '</svg>')

# --- Figure 3: the binary tree for the traversals ------------------------
T = {'A': (220, 50), 'B': (120, 150), 'C': (320, 150),
     'D': (60, 250), 'E': (180, 250), 'F': (390, 250), 'G': (130, 350)}
svg = head(440, 400, 'binary tree for the inorder, preorder and postorder traversals',
           'binary tree for the traversals')


def link(a, b):
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>'
            % (x1 + ux * R, y1 + uy * R, x2 - ux * R, y2 - uy * R, STROKE))


svg += link(T['A'], T['B']) + link(T['A'], T['C'])
svg += link(T['B'], T['D']) + link(T['B'], T['E'])
svg += link(T['E'], T['G']) + link(T['C'], T['F'])
for k, (x, y) in T.items():
    svg += node(x, y, k)
write('ds-2027-fig3.svg', svg + '</svg>')
