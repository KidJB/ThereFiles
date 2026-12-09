from identity import *
import sys,os
def overview():
    ids=sorted((ROOT/'Previews').glob('CCR-???'))
    sheet=Image.new('RGB',(1100,220*((len(ids)+3)//4)),WHITE)
    for i,folder in enumerate(ids):
        file=folder/'product.png'
        if file.is_file():
            try:
                im=Image.open(file);im.thumbnail((275,196));x=i%4*275;y=i//4*220
                sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((x+10,y+197),folder.name,fill=BLACK)
            except OSError:pass
    path=Path(os.environ['TEMP'])/'ccr_review_sheet.jpg'
    sheet.save(path,quality=90);print(path)
if __name__=='__main__':overview()