from PIL import Image
a=Image.new('RGB',(1008,1008),'#999')
for i,k in enumerate('seyir sol sag terminal ariza iptal anons'.split()):
 a.paste(Image.open('png/'+k+'.png').resize((332,332)),(i%3*336,i//3*336))
a.save('../work/sq.jpg',quality=94)
