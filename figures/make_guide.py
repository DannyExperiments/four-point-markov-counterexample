"""Rebuild the animated GIF and the offline plot using Python and Pillow."""
import argparse
import itertools
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).parent
CHARACTERS = ((1, -1, -1, 1), (1, 1, -1, -1), (1, -1, 1, -1))
STARTS = ((-.13, .074, .020), (-.045, -.030, .078),
          (.052, -.073, -.053), (.136, .028, -.072))
COLORS = ('#bc541e', '#6748ad', '#1267ac', '#9a3453')


def stationarity_step(p):
    """Solve for the stationary law by normalized pivoted elimination."""
    kernel = [[0.] * 4 for _ in p]
    for x, a, b in itertools.product(range(4), repeat=3):
        winner = a if x ^ a >= x ^ b else b
        kernel[x][winner] += p[a] * p[b]
    rows = [[kernel[i][j] - int(i == j) for i in range(4)] + [0.] for j in range(3)]
    rows.append([1., 1., 1., 1., 1.])
    for col in range(4):
        pivot = max(range(col, 4), key=lambda i: abs(rows[i][col]))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [v / rows[col][col] for v in rows[col]]
        for i in range(4):
            if i != col:
                scale = rows[i][col]
                rows[i] = [a - scale*b for a, b in zip(rows[i], rows[col])]
    q = [row[-1] for row in rows]
    assert min(q) > 0 and abs(sum(q)-1) < 1e-12
    return q


def paths():
    result = []
    for start in STARTS:
        p = [.25 + sum(c*h[i]/2 for c, h in zip(start, CHARACTERS)) for i in range(4)]
        path = []
        for _ in range(27):
            path.append([sum(v*k for v, k in zip(p, h))/2 for h in CHARACTERS])
            p = stationarity_step(p)
        result.append(path)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', required=True, help='TrueType sans-serif font file')
    args = parser.parse_args()
    font = lambda size: ImageFont.truetype(args.font, size)
    large, reg, small = font(32), font(18), font(15)
    trajectories = paths()
    frames = []
    for index in range(60):
        theta = math.radians(24 + 22 * math.sin(2*math.pi*index/60))
        def project(v):
            x, y, z = v
            xx, depth = x*math.cos(theta) - y*math.sin(theta), x*math.sin(theta) + y*math.cos(theta)
            return (436+1480*xx, 261+1480*(depth*.40-z*.9165))
        image = Image.new('RGB', (880,545), '#faf9f3')
        pen = ImageDraw.Draw(image)
        pen.text((30,20),'Four laws approach a line of fixed laws',font=large,fill='#162d38')
        pen.text((32,66),'Local view of the probability simplex   /   farthest of two samples',font=reg,fill='#385762')
        for h in [-.08,-.04,0,.04,.08]:
            pen.line([project((-.17,h,0)),project((.17,h,0))],fill='#d4dcd4',width=1)
        for h in [-.16,-.12,-.08,-.04,0,.04,.08,.12,.16]:
            pen.line([project((h,-.08,0)),project((h,.08,0))],fill='#d4dcd4',width=1)
        pen.line([project((-.17,0,0)),project((.17,0,0))],fill='#177d68',width=4)
        ox,oy=project((0,0,0));pen.ellipse((ox-4,oy-4,ox+4,oy+4),fill='#162d38')
        pen.text((ox+8,oy+7),'uniform',font=small,fill='#263c46')
        for tr,col in zip(trajectories,COLORS):
            end=min(26,1+index//2)
            pts=[project(p) for p in tr[:end+1]]
            pen.line(pts,fill=col,width=3)
            sx,sy=pts[0];pen.ellipse((sx-5,sy-5,sx+5,sy+5),fill='#faf9f3',outline=col,width=2)
            x,y=pts[-1];pen.ellipse((x-4,y-4,x+4,y+4),fill=col)
        pen.line([(32,450),(62,450)],fill='#177d68',width=4)
        pen.text((73,439),'Interior fixed laws (s, t, t, s)',font=reg,fill='#162d38')
        pen.text((449,439),'Open circle: initial law     Dot: current law',font=reg,fill='#162d38')
        pen.text((32,484),'At the uniform point the two transverse multipliers are 2/3 and 4/5.',font=reg,fill='#385762')
        frames.append(image)
    frames[0].save(ROOT/'guide.gif',save_all=True,append_images=frames[1:],duration=135,loop=0)
    template = (ROOT/'viewer-template.html').read_text()
    (ROOT/'explore.html').write_text(template.replace('/*TRAJECTORIES*/[]', json.dumps(trajectories, separators=(',',':'))))


if __name__ == '__main__':
    main()
