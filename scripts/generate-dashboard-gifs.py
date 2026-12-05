"""Animated annotations of official public Inframan dashboard screenshots.
These are visual guides, not recordings of a live console session.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P=Path(__file__).resolve().parents[1]/'dist/assets/guides'
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18)
bold=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',20)
# Source coordinates are normalized to each public screenshot.
items=[('03-connect-github',3,[(.005,.17,.118,.21,'1  Open GitHub authentication'),(.145,.41,.37,.45,'2  Choose personal account or organization'),(.138,.17,.985,.33,'3  Your installed GitHub App appears here')],.48),('05-create-app',1,[(.90,.10,.985,.14,'1  Applications → New application'),(.138,.21,.414,.34,'2  Your configured applications appear here'),(.145,.27,.405,.30,'3  Repository and branch stay visible')],.40),('06-deploy',4,[(.20,.17,.28,.205,'1  Open the Deployments tab'),(.161,.38,.951,.62,'2  Follow clone → build → deploy'),(.161,.24,.25,.27,'3  Confirm the deployed status')],.65)]
for slug,n,highlights,bottom in items:
 src=Image.open(P/f'dashboard-{n}.png').convert('RGB');sw,sh=src.size
 # Crop unused lower screen space, preserve real UI and labels.
 crop=src.crop((0,0,sw,int(sh*bottom)))
 base=Image.new('RGB',(1120,560),'#080a0b')
 crop.thumbnail((1088,430),Image.Resampling.LANCZOS);ox=(1120-crop.width)//2;oy=80
 base.paste(crop,(ox,oy));ratio=crop.width/sw
 frames=[]
 for j,(x1,y1,x2,y2,label) in enumerate(highlights):
  for pulse in [0,1,2,1]:
   frame=base.copy();d=ImageDraw.Draw(frame)
   d.text((24,20),label,font=bold,fill='#f1f3f4')
   d.rounded_rectangle((ox+x1*sw*ratio,oy+y1*sh*ratio,ox+x2*sw*ratio,oy+y2*sh*ratio),radius=7,outline=['#59b4c3','#8dd9e4','#c2f2f7'][pulse],width=3)
   d.text((24,520),'OFFICIAL DASHBOARD · ANIMATED HIGHLIGHTS · NOT A LIVE RECORDING',font=font,fill='#91a0a5')
   d.text((1030,520),f'{j+1} / 3',font=font,fill='#59b4c3')
   frames.append(frame)
 strip=Image.new('RGB',(1120,560*3))
 for i in range(3):strip.paste(frames[i*4],(0,560*i))
 pal=strip.quantize(colors=192)
 q=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
 q[0].save(P/f'{slug}.gif',save_all=True,append_images=q[1:],duration=650,loop=0,optimize=True)
 frames[0].save(P/f'{slug}.png',optimize=True)
 print(slug,(P/f'{slug}.gif').stat().st_size)
