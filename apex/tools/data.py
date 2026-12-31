from PIL import Image,ImageDraw
from pathlib import Path
names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King']
frames=[2403,2382,2384,2327,11835,12700,9168,12023]
def ref(i):return Path('/tmp/'+('c' if i==2 else 'film')+f'/{frames[i]}.jpg')
# centered 5:3 crop
boxes=[(435,556,912),(544,426,1170),(1732,459,685),(835,485,972),(650,430,1090),(974,400,1333),(1100,572,690),(1262,414,902)]
def box(i):
 x,y,w=boxes[i]; w=min(w,1333);h=round(w*.6);l=max(0,min(1920-w,x-w//2));t=max(0,min(800-h,y-h//2));return (l,t,l+w,t+h)
def photo(i):return Image.open(ref(i)).crop(box(i)).resize((500,300))
if __name__=='__main__':
 board=Image.new('RGB',(1000,1200))
 for i in range(8):
  pic=photo(i);d=ImageDraw.Draw(pic)
  for x in range(0,500,50):
   for y in range(0,300,50):d.line((x,y,x+2,y),fill='white')
   d.text((x,0),str(x),'white')
  for y in range(50,300,50):d.text((0,y),str(y),'white')
  board.paste(pic,(i%2*500,i//2*300))
 board.save('/tmp/refs8.jpg',quality=96)
