from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from PIL import Image
import pymupdf as pdf,sys,shutil,zipfile
assert len(sys.argv)==7
files=[]
with zipfile.ZipFile('origami.zip','w') as z:
 for i,path in enumerate(sys.argv[1:]):
  f=f'origami-{2*i+1:02}-{2*i+2:02}.png'
  shutil.copyfile(path,f);z.write(f);files.append(f)
  im=Image.open(f);w,h=im.size
  print(f,w,h,min(im.convert('L').crop((w//2,0,w//2+1,h)).getdata()))
for k in [1,2]:
 name=f'origami-{k*6}p.pdf'
 width=1920//k
 c=Canvas(name,pagesize=(width,1080))
 c.setTitle('그림자 회사 · 종이학');c.setSubject('Samuel Marks의 게시글을 각색한 창작 만화')
 for f in files:
  for j in range(k):
   c.drawImage(f,-j*width,0,1920,1080,preserveAspectRatio=True,anchor='c')
   c.showPage()
 c.save()
 d=pdf.open(name);assert len(d)==6*k
 m=Image.new('RGB',(960,810),'white')
 for i,page in enumerate(d):
  pix=page.get_pixmap(matrix=pdf.Matrix(.25,.25))
  m.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(i%(2*k)*pix.width,i//(2*k)*270))
 m.save(f'validation/check{k}.jpg',quality=95)
