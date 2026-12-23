from PIL import Image
for id in ('ariza','iptal','anons'):
 a=Image.open('png/'+id+'.png').convert('L')
 y=[i for i in range(120,360) if a.crop((0,i,1920,i+1)).getextrema()[0]<128]
 print(id,min(y)-120,359-max(y),[(i,j) for i,j in zip(y,y[1:]) if j-i>3])

