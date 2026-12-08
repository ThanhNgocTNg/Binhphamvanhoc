import sys, math; import os; _d=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_d,'..','..','scripts')); sys.path.insert(0,_d)
import lib
from lib import *
from vgfig import vfig, vdog, P, mix
from bases import sky_night, flame
def wall_swirl(c1,c2,c3):
    return rect(0,0,1280,720,c1)+"".join(path(f"M{x} -20 C{x+60} 150,{x-60} 330,{x+40} 520 S{x-30} 700,{x+20} 760",w=46,col=[c2,c3][i%2],op=0.85) for i,x in enumerate(range(-40,1340,90)))
F={}
# 1. Lão Hạc và cậu Vàng trước túp lều, trời sao
F["1_laohac_cauvang"]=dict(svg=lambda: (sky_night()+circ(1060,140,70,"#F2C230",5)+poly([(0,470),(1280,430),(1280,720),(0,720)],"#C9962A")
   +poly([(0,560),(1280,520),(1280,720),(0,720)],"#B07A22")+flame(70,520,440,110)+flame(180,500,330,90,"#2E5A36")+flame(1210,480,400,100)
   +hut(330,380,1.15)+vfig(720,690,1.05,"lao","smile","stand",arms=[(-80,40,60,200)])+vdog(860,520,0.8)),
   vortices=[(640,170,240,1),(330,120,150,-1),(900,260,170,1)], stars=[(1060,140,70),(180,70,18),(520,60,16),(800,90,14),(1180,300,15)])
# 2. Cận cảnh Lão Hạc khóc (chân dung)
F["2_laohac_khoc"]=dict(svg=lambda: (wall_swirl("#2E5A5A","#3E7A6E","#24484E")+"".join(circ(x,y,14,"#E8C45A",4) for x,y in [(150,120),(1120,160),(200,560),(1080,520),(980,80)])
   +vfig(640,740,1.25,"lao","cry","bust")),
   vortices=[], stars=[])
# 3. Chí Phèo say rượu bên bờ sông, Thị Nở
F["3_chipheo_thino"]=dict(svg=lambda: (sky_night()+circ(980,130,60,"#F2D060",5)+poly([(0,500),(1280,470),(1280,720),(0,720)],"#2E4A3A")
   +rect(0,650,1280,70,"#2A5C8A")+"".join(path(f"M{x} 685 q30 -10 60 0",w=6,col="#F2D060") for x in range(40,1280,140))
   +"".join(g(poly([(-12,0),(12,0),(8,-h),(-8,-h)],"#5E7A3A")+"".join(poly([(0,-h),(lx,-h+ly),(lx*0.9,-h+ly+40)],"#4E8A3E",4) for lx,ly in [(-150,-40),(140,-60),(-110,-120),(100,-130)]),f"translate({x},{y})") for x,y,h in [(120,580,330),(1190,580,340)])
   +vfig(520,640,0.95,"chiphe","talk","stand",nod=8,arms=[(-80,40,-150,180),(80,40,170,-40)])+vfig(790,630,0.92,"thino","smile","sit",flip=True)),
   vortices=[(600,160,260,1),(1000,130,150,-1)], stars=[(980,130,60),(200,90,16),(420,60,14),(760,70,15),(1200,200,14)])
# 4. Đoạn bình: người dẫn chuyện mũ rơm + Xuân Tóc Đỏ trên đồng lúa
F["4_binh_nguoidanchuyen"]=dict(svg=lambda: (rect(0,0,1280,720,"#6FA8DC")+"".join(path(f"M-20 {y} C300 {y-30},600 {y+30},900 {y-15} S1200 {y+20},1300 {y}",w=50,col=c,op=0.9) for y,c in [(50,"#8CC0E8"),(140,"#5E98D0"),(230,"#A8D4F0")])
   +circ(1120,110,70,"#F7D44A",5)+poly([(0,330),(1280,300),(1280,720),(0,720)],"#D9A520")
   +"".join(path(f"M{x} 720 C{x+20} 560,{x+60} 420,{x+90} 330",w=14,col=c) for x,c in zip(range(-200,1400,70),["#E8B830","#C99020","#F0CC50"]*30))
   +vfig(860,640,0.95,"xuanvest","smile","stand",arms=[(80,40,190,-70)])
   +ell(250,560,245,245,"#3E7A6E",8)+vfig(250,805,1.0,"hoasi","talk","bust")),
   vortices=[(300,110,200,1),(760,130,200,-1)], stars=[(1120,110,70)])
