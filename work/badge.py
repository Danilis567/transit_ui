from PIL import Image
for name in ['ariza','iptal','anons']:
 a=Image.open('png/'+name+'.png').crop((36,24,108,96))
 coords=[(x,y) for y in range(72) for x in range(72) if (x-35.5)**2+(y-35.5)**2<30**2 and a.getpixel((x,y))[1]>155]
 x,y=zip(*coords)
 print(name,min(x),71-max(x),min(y),71-max(y))
 a.resize((216,216)).save('work/'+name+'badge.png')
