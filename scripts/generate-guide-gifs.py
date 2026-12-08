"""Create schematic, documentation-based GIF and WebP animations.
Run with Python 3 and Pillow. All generated assets stay in dist/assets/guides.
"""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont, ImageSequence

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist/assets/guides'
OUT.mkdir(parents=True, exist_ok=True)
WEBP_GUIDES = {'01-connect-cloud', '02-provision', '04-add-domain'}
W, H, S = 960, 560, 2
BG='#080a0b'; PANEL='#111517'; LINE='#2a3033'; PURPLE='#59b4c3'; MUTED='#969fa4'; WHITE='#f1f3f4'; GREEN='#94d5b3'
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
MONO='/System/Library/Fonts/SFNSMono.ttf'
def font(n,bold=False,mono=False):
    return ImageFont.truetype(MONO if mono else BOLD if bold else FONT, n*S)
def rect(d,box,fill,outline=None,r=10,width=1):
    d.rounded_rectangle(tuple(int(x*S) for x in box),r*S,fill=fill,outline=outline,width=width*S)
def txt(d,xy,text,n=16,fill=WHITE,bold=False,mono=False):
    d.text((xy[0]*S,xy[1]*S),text,font=font(n,bold,mono),fill=fill)
def line(d,points,fill=LINE,width=1):d.line([(int(x*S),int(y*S)) for x,y in points],fill=fill,width=width*S)
def check(d,x,y,color=GREEN):line(d,[(x,y+5),(x+5,y+10),(x+15,y)],color,2)

DATA=[
('01-connect-cloud','Connect your cloud account','Give Inframan an identity in your own cloud.',
 ['Open Settings','Add cloud account','Run the script','Click Verify'],[
 ('navigate','Settings','Cloud accounts','Add cloud account'),
 ('form','Name|My production cloud','Cloud|Google Cloud or AWS','ID|Your project or account ID'),
 ('terminal','Open your cloud shell','Review the generated script','Paste and run it in your account'),
 ('success','Cloud account verified','Keyless access is configured','Next: create your infrastructure')]),
('02-provision','Provision your infrastructure','Create the foundation your application will run on.',
 ['New Infrastructure','Choose your region','Provision cluster','Finish setup'],[
 ('navigate','Infrastructure','New Infrastructure','Choose a verified account'),
 ('form','Name|production','Cloud account|Your verified account','Region|Choose your region'),
 ('progress','Provision cluster','Cluster  /  Network  /  Platform','Usually 10–15 minutes'),
 ('success','Infrastructure ready','If prompted: run setup, then Verify','Connect GitHub while provisioning runs')]),
('03-connect-github','Connect your GitHub repository','Create a GitHub App owned by you or your organization.',
 ['GitHub settings','Choose the owner','Create the app','Install on repos'],[
 ('navigate','Settings','GitHub authentication','Connect your GitHub account'),
 ('choices','Who should own the app?','Personal account','Organization'),
 ('navigate','GitHub','Create the private GitHub App','Review its permissions'),
 ('success','GitHub connected','Install the app on selected repositories','Next: give your app a domain')]),
('04-add-domain','Point your domain at the infrastructure','Use the load balancer address shown in Inframan.',
 ['Open Domains','Create A record(s)','Add the domain','Wait for Active'],[
 ('navigate','Your infrastructure','Domains','Copy the load balancer IP address'),
 ('dns','Your DNS provider','api.example.com','Load balancer IP(s)'),
 ('navigate','Application Domains','Add your domain','DNS must point directly to the load balancer'),
 ('success','Domain active','The HTTPS certificate is ready','Next: attach it to your service')]),
('05-create-app','Create and configure your application','Select your code, then review what will be deployed.',
 ['New application','Select code','Review services','Open PR'],[
 ('navigate','Applications','New application','Choose where your app runs'),
 ('form','GitHub account|Your connected account','Repository|your-team / your-app','Branch|main'),
 ('form','Service port|Your web server port','Domain|api.example.com','Scaling|Resource-based (HPA)'),
 ('pullrequest','Open a configuration PR','inframan.yaml','Review the generated configuration')]),
('06-deploy','Merge the PR. Watch your first release.','Your code moves through a repeatable delivery workflow.',
 ['Review the PR','Merge changes','Follow Deployments','Open your app'],[
 ('pullrequest','Review in GitHub','inframan.yaml','Check the diff before you merge'),
 ('navigate','Merge the pull request','Push to the matched pipeline branch','Your first release starts'),
 ('progress','Deployments','Clone  /  Build  /  Deploy','Follow the release in the console'),
 ('success','Your application is live','https://api.example.com','Metrics, logs and alerts: Observability')]),
]

def scene(data,active,phase):
    slug,title,subtitle,labels,panels=data
    im=Image.new('RGB',(W*S,H*S),BG);d=ImageDraw.Draw(im)
    for x in range(0,W,40):line(d,[(x,0),(x,H)],'#101415')
    for y in range(0,H,40):line(d,[(0,y),(W,y)],'#101415')
    txt(d,(30,25),'INFRAMAN / VISUAL QUICKSTART',11,PURPLE,mono=True)
    txt(d,(30,57),title,27,bold=True)
    txt(d,(30,96),subtitle,15,MUTED)
    for i,label in enumerate(labels):
        y=151+i*76
        fill='#162c30' if i==active else '#101416'
        border='#59b4c3' if i==active else '#293134'
        rect(d,(30,y,272,y+58),fill,border,r=9)
        rect(d,(44,y+15,71,y+42),'#59b4c3' if i==active else '#263033',r=7)
        txt(d,(52,y+20),str(i+1),13,'#071619' if i==active else '#a1aaad',bold=True)
        txt(d,(84,y+21),label,15,WHITE if i==active else '#9ba5a9',bold=i==active)
        if i<3:line(d,[(57,y+60),(57,y+73)],'#467780' if i<active else '#293235',2)
    rect(d,(302,151,930,467),PANEL,LINE,r=12)
    for i,color in enumerate(['#4f8088','#435256','#303b3f']):d.ellipse(((324+i*15)*S,169*S,(330+i*15)*S,175*S),fill=color)
    txt(d,(386,165),'WORKFLOW ILLUSTRATION',10,'#83969b',mono=True)
    line(d,[(303,190),(929,190)],LINE)
    kind,a,b,c=panels[active]
    if kind=='form':
        for j,value in enumerate([a,b,c]):
            label,val=value.split('|');y=211+j*76
            txt(d,(326,y),label,11,MUTED)
            rect(d,(326,y+20,906,y+60),'#10121b','#467780' if j==active%3 else '#2a3236',r=6)
            txt(d,(341,y+32),val,15,WHITE)
    elif kind=='terminal':
        txt(d,(328,215),a,19,bold=True)
        rect(d,(326,259,906,399),'#0c1017','#343140',r=7)
        txt(d,(345,278),'$  '+b,14,'#b6a0d4',mono=True)
        txt(d,(345,315),'>  '+c,13,'#b6bfcd',mono=True)
        txt(d,(345,356),'[ setup runs in your cloud ]',12,'#77bda4',mono=True)
    elif kind=='choices':
        txt(d,(328,219),a,20,bold=True)
        for j,label in enumerate([b,c]):
            x=328+j*289;rect(d,(x,277,x+266,377),'#152023','#3e686f',r=9)
            txt(d,(x+20,315),label,17,WHITE,bold=True)
        txt(d,(328,410),'Organization setup needs owner rights.',12,MUTED)
    elif kind=='dns':
        txt(d,(328,216),a,20,bold=True)
        for x,label in [(328,'TYPE'),(418,'HOST'),(645,'POINTS TO')]:txt(d,(x,269),label,11,MUTED,mono=True)
        rect(d,(326,296,906,359),'#152023','#3e686f',r=6)
        txt(d,(342,318),'A',16,PURPLE,bold=True);txt(d,(418,319),b,15);txt(d,(645,319),c,14)
        txt(d,(328,390),'AWS: add one A record per load balancer IP.',12,MUTED)
        txt(d,(328,414),'Use DNS-only records; turn proxying off.',12,MUTED)
    elif kind=='progress':
        txt(d,(328,219),a,22,bold=True)
        parts=b.split('  /  ')
        for j,label in enumerate(parts):
            x=328+j*194;rect(d,(x,282,x+178,352),'#152023','#3e686f',r=8)
            if j<active:check(d,x+16,309)
            txt(d,(x+41,309),label,14)
        txt(d,(328,398),c,14,MUTED)
    elif kind=='pullrequest':
        txt(d,(328,216),a,20,bold=True)
        rect(d,(326,264,906,365),'#152023','#3e686f',r=7)
        txt(d,(347,282),'+  '+b,19,PURPLE,mono=True)
        txt(d,(347,322),'configuration / ready for review',12,MUTED,mono=True)
        txt(d,(328,402),c,14,MUTED)
    elif kind=='success':
        d.ellipse((328*S,215*S,376*S,263*S),fill='#213e35',outline='#4d8d73',width=2*S);check(d,342,233)
        txt(d,(393,224),a,22,WHITE,bold=True)
        txt(d,(328,300),b,17,GREEN)
        txt(d,(328,341),c,14,MUTED)
        rect(d,(328,397,906,429),'#1c2928','#345349',r=6)
        txt(d,(341,406),'READY FOR THE NEXT STEP',10,GREEN,mono=True)
    else:
        txt(d,(328,218),a,19,PURPLE,bold=True)
        rect(d,(326,270,906,337),'#152023','#3e686f',r=7)
        txt(d,(346,293),b,19,bold=True)
        txt(d,(328,375),c,14,MUTED)
        line(d,[(329,409),(885,409)],'#302c3e',2)
    for i in range(4):
        x=30+i*224
        line(d,[(x,503),(x+209,503)],'#302a3d',3)
        if i<active:line(d,[(x,503),(x+209,503)],'#59b4c3',3)
        elif i==active:line(d,[(x,503),(x+int(209*phase),503)],PURPLE,3)
    txt(d,(30,523),'SCHEMATIC GUIDE  ·  NOT A CONSOLE RECORDING',10,'#736b82',mono=True)
    txt(d,(849,520),f'{active+1} / 4',13,PURPLE,mono=True)
    return im.resize((W,H),Image.Resampling.LANCZOS)

for data in DATA:
    frames=[scene(data,active,phase/5) for active in range(4) for phase in range(1,6)]
    poster=scene(data,3,1)
    poster.save(OUT/(data[0]+'.png'),optimize=True)
    strip=Image.new('RGB',(W,H*4))
    for i in range(4):strip.paste(frames[i*5],(0,H*i))
    palette=strip.quantize(colors=192)
    quantized=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
    slug = data[0]
    gif = OUT / f'{slug}.gif'
    quantized[0].save(gif,save_all=True,append_images=quantized[1:],duration=400,loop=0,optimize=True,disposal=1)
    if slug in WEBP_GUIDES:
        with Image.open(gif) as animation:
            motion_frames = [frame.convert('RGB') for frame in ImageSequence.Iterator(animation)]
        motion_frames[0].save(OUT / f'{slug}-motion.webp', save_all=True,
                              append_images=motion_frames[1:], duration=400, loop=0, lossless=True, method=6)
    print(slug,gif.stat().st_size)
