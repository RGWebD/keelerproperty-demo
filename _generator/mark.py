from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
import json
f=TTFont('fonts/PinyonScript.ttf'); gs=f.getGlyphSet(); g=f.getBestCmap()[ord('K')]
bp=BoundsPen(gs); gs[g].draw(bp); x0,y0,x1,y1=bp.bounds
pen=SVGPathPen(gs); gs[g].draw(pen)
# fit into box centered at (32,45), height 20 (svg y down)
h=y1-y0; w=x1-x0; s=25/w
tx=32-(x0+w/2)*s; ty=55+y0*s
tr=f"translate({tx:.2f} {ty:.2f}) scale({s:.4f} {-s:.4f})"
json.dump({"d":pen.getCommands(),"t":tr},open('kpath.json','w'))
print(w*s,h*s)
