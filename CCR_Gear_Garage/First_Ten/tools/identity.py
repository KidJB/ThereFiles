from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import gpaint as p

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / 'CCR_Branding'
TEX = ROOT / 'Textures'
RED, WHITE, BLACK = '#CA202C', '#FFF6E7', '#202329'

def write(im, folder, name):
    folder.mkdir(parents=True, exist_ok=True)
    im.save(folder / name)

def wordmark():
    face = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', 360)
    for mono, name in [(False,'ccr_logo.png'),(True,'ccr_logo_mono.png')]:
        img = Image.new('RGBA',(1200,520))
        draw = ImageDraw.Draw(img)
        draw.text((38,0),'CCR',font=face,fill=WHITE if mono else RED,
                  stroke_width=0 if mono else 9,stroke_fill=BLACK)
        write(img.crop(img.getchannel('A').getbbox()),BRAND,name)
    for kind, fn in {'Metallic_finishes':lambda:p.env(256,256,'chrome'),
           'Carbon_fiber':lambda:p.carbon(256,256), 'Rubber':lambda:p.rubber(256,256),
           'Painted_metal':lambda:p.painted(256,256,'red'), 'Brushed_aluminum':lambda:p.brushed(256,256),
           'Plastic':lambda:p.plastic(256,256), 'Leather':lambda:p.leather(256,256),
           'Fabric':lambda:p.fabric(256,256),'Decorative_details':lambda:p.diamond(256,256)}.items():
        data = np.uint8(np.clip(fn(),0,1)*255)
        write(Image.fromarray(data),TEX/kind,kind.lower()+'.png')

if __name__=='__main__':
    wordmark()