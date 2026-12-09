from identity import *
import math
from PIL import ImageFilter

def font(n,sz):
    return ImageFont.truetype('C:/Windows/Fonts/'+n+'.ttf',sz)

def text(d,x,y,s,size,ink,face='bahnschrift',anchor='mm'):
    d.text((x,y),s,font=font(face,size),fill=ink,anchor=anchor)

def brand(im,x,y,w,h,ink=WHITE):
    src=Image.open(BRAND/'ccr_logo_mono.png')
    src.thumbnail((int(w),int(h)),Image.Resampling.LANCZOS)
    im.paste(ink,(int(x-src.width/2),int(y-src.height/2),int(x-src.width/2)+src.width,int(y-src.height/2)+src.height),src.getchannel('A'))

def line(d,xy,color,width): d.line(xy,fill=color,width=width)
def bolt(d,x,y,r):
    d.ellipse((x-r,y-r,x+r,y+r),fill='#9f9a8b',outline='#14191c',width=2)
    line(d,(x-r*.5,y+r*.5,x+r*.5,y-r*.5),'#4a4b47',2)

def panel(key,kind,role):
    config={
      'floorjack':('PIT LIFT','02 T','#a31121','#fff2d6','HYDRAULIC SERVICE'),
      'toolchest':('WORKS','05','#31363a','#e3e2d6','GARAGE TOOL DIVISION'),
      'racehelmet':('APEX','06','#f4ede1','#171d25','RACE EQUIPMENT'),
      'neonsign':('GEAR GARAGE','07','#182129','#ffecd6','MIDNIGHT MOTOR CLUB'),
      'v8engine':('SUPERCHARGED','V8','#8d1723','#efddbc','COMPETITION ENGINES'),
      'championcup':('GRAND CHAMPION','01','#d7b478','#302218','CHAMPIONSHIP SERIES'),
      'founderscar':('FOUNDERS','10','#f3ebd9','#222835','HOMOLOGATION SERIES')}
    title,no,bg,fg,unit=config[key]
    W,H=((1040,370) if role=='face' else (960,300))
    img=Image.new('RGB',(W,H),bg)
    d=ImageDraw.Draw(img)
    if key=='neonsign' and role=='face':
        for y in range(15,H,22): line(d,(0,y,W,y),'#24313a',2)
        glow=Image.new('RGBA',img.size)
        gd=ImageDraw.Draw(glow)
        face=font('ariblk',168)
        gd.text((W*.5,105),'CCR',anchor='mm',font=face,fill='#f5463d',stroke_width=8,stroke_fill='#e72931')
        gd.text((W*.5,259),'GEAR GARAGE',anchor='mm',font=font('bahnschrift',100),fill='#66cabe')
        img=Image.alpha_composite(img.convert('RGBA'),glow.filter(ImageFilter.GaussianBlur(16))).convert('RGB')
        d=ImageDraw.Draw(img)
        d.text((W*.5,105),'CCR',anchor='mm',font=face,fill='#381e24',stroke_width=5,stroke_fill='#ffb3a5')
        text(d,W*.5,259,'GEAR GARAGE',100,'#c2fff1')
        for x in (80,W-80): line(d,(x,90,x,275),'#932c38',6)
    elif role=='face' and key=='championcup':
        for y in range(H): line(d,(0,y,W,y),tuple(int(v*(.95+.07*math.sin(y*.025))) for v in (217,182,120)),1)
        for off in (14,25): d.rounded_rectangle((off,off,W-off,H-off),radius=19,outline='#714e2f',width=3)
        brand(img,W/2,87,255,73,fg);text(d,W/2,200,title,94,fg,'timesbd')
        text(d,W/2,301,'CAR CLUB RACING   /   CHAMPIONSHIP SERIES',31,fg)
    elif role=='face' and key=='founderscar':
        d.polygon([(0,H*.68),(W,H*.22),(W,H*.41),(0,H*.87)],fill=RED)
        d.polygon([(0,H*.9),(W,H*.44),(W,H*.48),(0,H*.94)],fill=BLACK)
        d.rounded_rectangle((45,48,365,H-47),radius=55,fill=BLACK)
        text(d,205,H*.50,no,205,WHITE,'ariblk')
        brand(img,W*.69,H*.30,410,110,BLACK);text(d,W*.73,H*.78,title+' EDITION',46,BLACK)
    elif role=='face' and key=='racehelmet':
        for a in (0,1):
            d.polygon([(W*.08+a*65,H),(W*.33+a*65,0),(W*.44+a*65,0),(W*.19+a*65,H)],fill=RED if a==0 else BLACK)
        brand(img,W*.68,H*.40,W*.43,H*.48,BLACK)
        text(d,W*.68,H*.76,'APEX   /   06',53,BLACK)
    elif role=='face':
        d.rectangle((0,0,W,H*.07),fill=RED if key!='floorjack' else WHITE)
        d.rectangle((0,H*.79,W,H),fill='#11191e')
        brand(img,W*.25,H*.4,W*.41,H*.48,fg)
        line(d,(W*.49,H*.17,W*.49,H*.65),fg,4)
        text(d,W*.73,H*.40,title,61 if len(title)>8 else 91,fg)
        text(d,W*.50,H*.88,unit+'     /     '+no,33,WHITE)
    else:
        d.rounded_rectangle((12,12,W-12,H-12),radius=25,outline=fg,width=5)
        brand(img,W*.24,H*.46,W*.32,H*.48,fg)
        text(d,W*.68,H*.35,title,64 if len(title)<10 else 47,fg)
        text(d,W*.68,H*.71,'GEAR GARAGE  /  '+no,38,fg)
    if key!='racehelmet' and key!='founderscar':
        for x in (31,W-31):
            for y in (32,H-32): bolt(d,x,y,7)
    return img

def hub(key):
    im=Image.new('RGB',(400,400),'#1b1e23');d=ImageDraw.Draw(im)
    for r,col in [(192,'#bcb7aa'),(183,'#444b50'),(158,'#191e21'),(136,'#81888b'),(98,'#242c32')]:
        d.ellipse((200-r,200-r,200+r,200+r),fill=col)
    for k in range(8):
        a=k*math.tau/8;x=200+119*math.cos(a);y=200+119*math.sin(a)
        bolt(d,x,y,13)
    if key=='championcup':
        d.ellipse((15,15,385,385),fill='#b1874c',outline='#513c2c',width=8)
        d.ellipse((34,34,366,366),fill='#241f21',outline='#f0cf86',width=9)
        text(d,200,100,'CHAMPION',34,'#f5d08a')
        brand(im,200,193,235,92,'#f5d08a')
        for x in [145,200,255]:text(d,x,275,'★',28,'#f5d08a','seguisym')
    else:brand(im,200,198,140,56)
    return im

if __name__=='__main__':
    for key in ['floorjack','toolchest','racehelmet','neonsign','v8engine','championcup','founderscar']:
        dest=BRAND/'Item_decals'/key
        for reg in ['face','small']:write(panel(key,None,reg),dest,reg+'.png')
        write(hub(key),dest,'hub.png')
    # Additional production elements for future atlases
    for folder,label,color in [('Warning_labels','CAUTION  /  LIFT POINT','#edbb41'),('Product_labels','CCR   /   WORKS DIVISION',WHITE),('Number_plates','CCR   /   010',WHITE)]:
        im=Image.new('RGB',(700,150),BLACK); d=ImageDraw.Draw(im)
        d.rectangle((4,4,695,145),outline=color,width=6);text(d,350,73,label,43,color)
        write(im,TEX/folder,'master.png')
    im=Image.new('RGBA',(512,256));d=ImageDraw.Draw(im)
    for x,ww,col in [(130,85,RED),(236,22,WHITE)]: d.polygon([(x,256),(x+ww,256),(x+150+ww,0),(x+150,0)],fill=col)
    write(im,TEX/'Racing_stripes','twin_flash.png')
    im=Image.open(TEX/'Fabric'/'fabric.png').resize((650,235));brand(im,325,119,430,135)
    d=ImageDraw.Draw(im)
    for x in range(22,624,11):
        for y in [13,219]: line(d,(x,y,x+6,y+2),WHITE,2)
    write(im,TEX/'Embroidery','crew_patch.png')
