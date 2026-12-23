from PIL import Image
a=Image.new("RGB",(820,7*160),'#404040')
for i,k in enumerate('seyir sol sag terminal ariza iptal anons'.split()):
 a.paste(Image.open('png/'+k+'.png').resize((820,154)),(0,i*160))
a.save('work/type.png')
