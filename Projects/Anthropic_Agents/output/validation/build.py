from reportlab.pdfgen.canvas import Canvas
from PIL import Image
import pymupdf as pdf
from pathlib import Path
import sys,shutil
from zipfile import ZipFile
files=[]
with ZipFile('shadow-v1.zip','w') as z:
 for i,src in enumerate(sys.argv[1:]):
  f=f'shadow-{2*i+1:02}-{2*i+2:02}-v1.png'
  shutil.copyfile(src,f);files.append(f);z.write(f)
  im=Image.open(f);w,h=im.size
  print(f,w,h,min(im.convert('L').crop((w//2,0,w//2+1,h)).getdata()))
for n in (1,2):
 width=1920//n
 name=f'shadow-{6*n}p-v1.pdf'
 c=Canvas(name,pagesize=(width,1080))
 c.setTitle('그림자 회사');c.setSubject('Samuel Marks 게시글을 바탕으로 한 창작 만화. 인물과 대화는 각색했습니다.')
 for f in files:
  for j in range(n):
   c.drawImage(f,-j*width,0,1920,1080,preserveAspectRatio=True,anchor='c')
   c.showPage()
 c.save()
 d=pdf.open(name);assert len(d)==6*n
 sheet=Image.new('RGB',(960,810),'white')
 for i,page in enumerate(d):
  pix=page.get_pixmap(matrix=pdf.Matrix(.25,.25))
  sheet.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(i%(2*n)*pix.width,i//(2*n)*270))
 sheet.save(f'validation/{n}.jpg',quality=93)
