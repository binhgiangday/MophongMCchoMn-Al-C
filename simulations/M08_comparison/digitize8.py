"""Digitize a locally supplied supplement and the three published figure panels.
No article files or images are distributed. Source keys and hashes in sources.csv.
"""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import sys
import numpy as np
import pandas as pd
from scipy.ndimage import label, find_objects
from PIL import Image
import fitz

DEST = Path("data/digitized")
JAVA = "10.1016/j.jmmm.2025.172921"
NIEVES = "10.1103/PhysRevB.96.224411"
PASKO = "10.1051/epjconf/20134006008"
COMP = ["Mn100Al100","Mn104Al96","Mn104Al96C2"]


def axis(p,a,b,lo,hi):
    return lo+(p-a)*(hi-lo)/(b-a)


def scatter(docx):
    # Consecutive original raster panels. Bounds are pixel centers, origin at upper left.
    ticks = [(264.5,1279.5,2.8,3.8,422.5,143,10),
             (197.5,1274.5,2.6,3.8,379.5,55,15),
             (306.5,1385.5,2.6,4.0,349.5,29,20)]
    rows = []
    for i,(x0,x1,l,h,y0,y1,j) in enumerate(ticks):
        name = f"word/media/image{i+2}.png"
        with ZipFile(docx) as z:
            a = np.array(Image.open(BytesIO(z.read(name))).convert("RGB"),dtype=int)
        mask = a[:,:,2]-a[:,:,0]>60
        # Join fragments of the bottom glyph interrupted by the horizontal zero axis.
        if i==2:
            mask[345:355,1316:1320] = True
        for sy,sx in find_objects(label(mask)[0]):
            width,height = sx.stop-sx.start,sy.stop-sy.start
            if width<8 or height<8:
                continue
            x,y = (sx.start+sx.stop-1)/2,(sy.start+sy.stop-1)/2
            merged = width>33 or height>33
            rows.append(dict(doi=JAVA,location="Supplement Fig S2",panel=["top","middle","bottom"][i],
                composition=COMP[i],source_image=name,px=x,py=y,width_px=width,height_px=height,
                tick_x0=x0,tick_x1=x1,d0_A=l,d1_A=h,tick_y0=y0,tick_y1=y1,J1tick_meV=j,
                distance_A=axis(x,x0,x1,l,h),J_meV=axis(y,y0,y1,0,j),
                dx_A=(width/2+2)*(h-l)/(x1-x0),dJ_meV=(height/2+2)*j/(y0-y1),
                kind="unresolved cloud center" if merged else "visible marker center",
                overlap="likely" if merged else "coincident possible",provenance="B",pair_id="NA",multiplicity="NA"))
    pd.DataFrame(rows).to_csv(DEST/"javaid_S2.csv",index=False,float_format="%.5f")


def pasko(pdf):
    # Points in PDF coordinates, origin top-left. Record equivalent 288 dpi pixel coordinates.
    rows = []
    with fitz.open(pdf) as f:
        for shape in f[2].get_drawings():
            r = shape["rect"]
            if not (r.x0>350 and r.y0<350 and shape["fill"] and len(shape["items"])==4):
                continue
            x,y = (r.x0+r.x1)/2,(r.y0+r.y1)/2
            heating = shape["fill"][0]==1
            inset = x>441 and y<265
            if inset:
                xa,xb,ta,tb,ya,yb,ma,mb = 442.66,526.79,700,900,264.85,177.79,0,16
            else:
                xa,xb,ta,tb,ya,yb,ma,mb = 354.42,524.61,300,900,359.38,195.76,-50,450
            rows.append(dict(doi=PASKO,composition="Mn54Al44C2",page=3,figure=4,field_T=1.4,ramp_K_min=5,
                 branch="heating" if heating else "cooling",panel="inset" if inset else "main",
                 px=4*x,py=4*y,T_K=axis(x,xa,xb,ta,tb),J_mT=axis(y,ya,yb,ma,mb),
                 dT_K=(tb-ta)/(xb-xa),dJ_mT=(mb-ma)/(ya-yb),provenance="B"))
    t = pd.DataFrame(rows).sort_values(["branch","panel","T_K"])
    assert len(t)==315 and t.T_K.between(299,901).all()
    t.to_csv(DEST/"pasko_F4.csv",index=False,float_format="%.5f")


def normalized(folder):
    # Read-off positions on calibrated 4x crops. Omit ambiguous occluded markers.
    rows = []
    def add(doi,sample,method,field,points,dx,dy):
        if doi==NIEVES:
            name,page,fig,xa,xb,ya,yb = "Nieves",6,8,140.5,945,599.5,109
        else:
            name,page,fig,xa,xb,ya,yb = "Javaid",3,2,136,959,554,81
        for x,y in points:
            rows.append(dict(source=name,doi=doi,page=page,figure=fig,composition=sample,method=method,
                         field_T=field,px=x,py=y,T_K=axis(x,xa,xb,0,800),ratio=axis(y,ya,yb,0,1),
                         dT_K=800*dx/(xb-xa),dratio=dy/(ya-yb),normalization="M(T)/M(0) as plotted",
                         provenance="B"))
    add(NIEVES,"Mn55Al45","experiment ref 34",.8,
        [(191,111),(242,113),(292,117),(342,124),(392,132),(442,140),(492,151),(543,164),
         (593,179),(644,202),(694,245),(719,272),(744,319),(759,381),(769,424),(779,479),
         (794,541),(819,599),(845,599),(895,599),(945,599)],4,4)
    add(NIEVES,"Mn53.5Al46.5","experiment ref 35",0,
        [(220,109),(280,116),(333,121),(384,133),(435,153)],5,5)
    add(JAVA,COMP[0],"published MC","NA",
        [(187,96),(213,103),(239,110),(264,118),(290,125),(316,133),(342,142),(368,150),
         (393,159),(419,169),(470,189),(496,199),(522,210),(548,222),(574,236),(599,251),
         (625,267),(651,285),(676,306),(702,333),(728,367),(753,421),(779,537)],4,5)
    add(JAVA,COMP[1],"published MC","NA",
        [(187,91),(213,96),(239,101),(264,106),(290,112),(316,119),(342,126),(368,134),
         (393,142),(419,151),(470,170),(496,180),(522,190),(548,202),(574,215),(599,229),
         (625,243),(651,261),(676,279),(702,303),(728,331),(753,369),(779,435),(805,541)],4,5)
    with fitz.open(folder/"4.pdf") as f:
        pix = f[5].get_pixmap(clip=fitz.Rect(45,56,300,250),matrix=fitz.Matrix(4,4))
        a = np.frombuffer(pix.samples,np.uint8).reshape(pix.height,pix.width,3).astype(float)
        red = (a[:,:,0]>190)&(a[:,:,1]<75)&(a[:,:,2]<75)
        points = []
        for x in range(154,991,10):
            ys = np.where(red[:,x])[0]
            # Exclude legend and inset using observed boundaries.
            ys = ys[~(((x<558)&(ys>=255)&(ys<=385))|((x<719)&(ys>=399)&(ys<=583)))]
            if len(ys) and np.ptp(ys)<38:
                points.append((x,np.median(ys)))
        add(NIEVES,"Mn50Al50","ASD",0,points,2,4)
    df = pd.DataFrame(rows)
    assert df.ratio.between(-.02,1.02).all()
    df.to_csv(DEST/"normalized.csv",index=False,float_format="%.5f")


if __name__=="__main__":
    folder = Path(sys.argv[1])
    scatter(folder/"1.docx")
    pasko(folder/"18.pdf")
    normalized(folder)
