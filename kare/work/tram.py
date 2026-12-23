import bpy as b, math,sys,os
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,str(Path.home()/'.codex/skills/blender-asset-qa/scripts'))
try: import qa_check
except ImportError: qa_check=None
s=b.context.scene
for o in list(s.objects):b.data.objects.remove(o,do_unlink=True)
s.render.engine='CYCLES'
pref=b.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX'
pref.get_devices()
for dev in pref.devices:dev.use=dev.type=='OPTIX'
s.cycles.device='GPU'
s.cycles.samples=22
s.cycles.max_bounces=4
s.cycles.use_denoising=True
s.view_settings.view_transform='Standard'
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.world.color=(.28,.32,.37)
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.22,.25,.3,1)
def mat(name,c,m=0,r=.35,e=0):
 a=b.data.materials.new(name);p=next(n for n in a.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
 for k,v in [('Base Color',(*c,1)),('Metallic',m),('Roughness',r),('Emission Color',(*c,1)),('Emission Strength',e)]:p.inputs[k].default_value=v
 return a
white=mat('Porselen',(.68,.7,.71),.18)
silver=mat('Alüminyum',(.48,.5,.52),.84,.24)
dark=mat('Fitil',(.009,.012,.016),.05,.49)
case=mat('Polimer',(.021,.027,.034),.37,.23)
glass=mat('Cam',(.018,.05,.075),.55,.12)
gold=mat('Tutamak',(.95,.42,.012),.3,.26)
glow=mat('Aydınlatma',(1,.94,.83),0,.3,3)
led=mat('Durum',(.03,.9,.45),0,.3,2)
def box(name,pos,dim,a,r=.004):
 b.ops.mesh.primitive_cube_add(size=1,location=pos)
 o=b.context.object;o.name=name
 for v in o.data.vertices:
  for j in range(3):v.co[j]*=dim[j]
 o.data.materials.append(a)
 if r:
  md=o.modifiers.new('Pah','BEVEL');md.width=r;md.segments=5;md.harden_normals=True
  o.modifiers.new('Normal','WEIGHTED_NORMAL')
 return o
def rod(p,q,r,a):
 d=Vector(q)-Vector(p)
 b.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=d.length,location=(Vector(p)+Vector(q))/2)
 o=b.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(a)
 for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
 return o
box('Gövde',(0,.14,1.5),(6,.12,3),dark)
box('Üst kapak',(0,.013,2.155),(1.667,.16,.395),white,.018)
box('Askı',(0,-.66,2.32),(.19,.085,.21),silver,.012)
box('Tavan bağlantısı',(0,-.66,2.39),(.31,.17,.05),case,.012)
box('Kasa',(0,-.66,1.96),(.612,.09,.612),case,.022)
box('Çerçeve',(0,-.707,1.96),(.589,.013,.589),dark,.006)
panel=box('Panel',(0,-.714,1.96),(.54,.003,.54),dark,0)
a=b.data.materials.new('Gösterge');nt=a.node_tree
tex=nt.nodes.new('ShaderNodeTexImage');em=nt.nodes.new('ShaderNodeEmission');out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
nt.links.new(tex.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],out.inputs[0])
panel.data.materials[0]=a
face=next(f for f in panel.data.polygons if f.normal.y<-.9)
uv=panel.data.uv_layers.active.data
points=[uv[i].uv.copy() for i in face.loop_indices]
u=min(q.x for q in points);v=min(q.y for q in points)
for i in face.loop_indices:
 co=panel.data.vertices[panel.data.loops[i].vertex_index].co
 uv[i].uv=(u+.25*(co.x/.54+.5),v+.25*(co.z/.54+.5))
coord=nt.nodes.new('ShaderNodeTexCoord')
mapping=nt.nodes.new('ShaderNodeMapping')
mapping.inputs['Scale'].default_value=(4,4,1)
mapping.inputs['Location'].default_value=(-4*u,-4*v,0)
nt.links.new(coord.outputs['UV'],mapping.inputs[0]);nt.links.new(mapping.outputs[0],tex.inputs[0])
panel.data.materials.append(dark)
for f in panel.data.polygons:f.material_index=0 if f.index==face.index else 1
box('Işık',(0,-.714,1.676),(.024,.002,.002),led,.0007)
box('Tavan',(0,-1.2,2.46),(6,3,.1),white)
box('Tavan oluğu',(0,-.12,2.38),(6,.39,.058),silver,.014)
for i in range(8):box('Izgara',(0,-.09-i*.018,2.351),(6,.009,.004),dark,.001)
for y in [-.4,-1.35]:
 box('Armatür',(0,y,2.395),(6,.155,.042),case)
 box('Şerit',(0,y,2.369),(6,.115,.016),glow)
box('Kapı rayı',(0,-.018,1.925),(1.74,.14,.052),silver)
box('Lastik',(0,-.032,1.888),(1.68,.088,.028),dark)
for side in [-1,1]:
 x=side*.39
 box('Kapı',(x,.02,.91),(.754,.115,1.93),white,.012)
 box('Conta',(side*.008,-.001,.91),(.014,.112,1.93),dark)
 box('Pencere fitili',(x,-.035,.99),(.644,.053,1.51),case,.026)
 box('Pencere',(x,-.059,.99),(.597,.018,1.458),glass,.009)
 box('Dikme',(side*.81,-.005,.95),(.08,.17,1.88),silver,.015)
 box('Yan panel',(side*1.44,.019,1.51),(1.175,.18,1.68),white,.02)
 box('Pencere kasası',(side*1.56,-.08,1.12),(1.125,.09,1.43),case,.04)
 box('Yan cam',(side*1.56,-.118,1.12),(1.045,.022,1.35),glass,.01)
 for z in [2.01,2.29]:
  rod((side*.786,-.07,z),(side*.786,-.066,z),.009,silver)
  box('Yuva',(side*.786,-.071,z),(.01,.002,.002),dark,0)
 rod((side*.875,-.29,.01),(side*.875,-.29,2.36),.017,gold)
 for z in [1.82,2.305]:
  rod((side*.875,-.29,z),(side*.875,-.05,z),.014,silver)
  rod((side*.875,-.29,z-.035),(side*.875,-.29,z+.035),.022,case)
 for j in range(26):
  box('Hoparlör',(side*(.603+j*.0046),-.067,2.155),(.0023,.002,.09),dark,.0008)
 for j in range(9):
  box('İkaz',(side*(.39+(j-4)*.031),-.041,1.811),(.018,.005,.033),gold if j%2 else dark,.001).rotation_euler[1]=.4
def light(p,q,power,size):
 b.ops.object.light_add(type='AREA',location=p)
 l=b.context.object;l.data.energy=power;l.data.shape='RECTANGLE';l.data.size=size;l.data.size_y=.42;l.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
light((0,-1.5,2.3),(0,0,1.8),23,2.8)
light((-1,-1.7,1),(0,0,2),8,1.4)
import random
random.seed(17)
square=panel.location.y<-.5
s.render.resolution_percentage=100
s.cycles.samples=36
s.cycles.max_bounces=5
s.cycles.adaptive_threshold=.024
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.066,.082,.11,1)
def surface(a,col,metal,rough,scale,strength):
 t=a.node_tree;n=t.nodes;p=next(i for i in n if i.type=='BSDF_PRINCIPLED')
 p.inputs['Base Color'].default_value=(*col,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 coord=n.new('ShaderNodeTexCoord');noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=scale;noise.inputs['Detail'].default_value=2
 t.links.new(coord.outputs['Object'],noise.inputs[0])
 bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=strength;bump.inputs['Distance'].default_value=.00018
 t.links.new(noise.outputs[0],bump.inputs['Height']);t.links.new(bump.outputs[0],p.inputs['Normal'])
 ramp=n.new('ShaderNodeMapRange');ramp.inputs['To Min'].default_value=rough*.55;ramp.inputs['To Max'].default_value=rough*1.45
 t.links.new(noise.outputs[0],ramp.inputs[0]);t.links.new(ramp.outputs[0],p.inputs['Roughness'])
surface(white,(.52,.515,.48),.16,.38,830,.32)
surface(silver,(.47,.48,.49),.9,.26,640,.24)
surface(case,(.019,.023,.028),.28,.32,960,.32)
surface(dark,(.008,.011,.014),.1,.43,900,.2)
surface(gold,(.94,.39,.009),.22,.28,520,.21)
surface(glass,(.063,.12,.15),.75,.085,13,.12)
# Anti-reflective glass
coat=nt.nodes.new('ShaderNodeBsdfPrincipled')
coat.inputs['Roughness'].default_value=.22;coat.inputs['Specular IOR Level'].default_value=.065
coat.inputs['Base Color'].default_value=(.005,.006,.009,1)
mix=nt.nodes.new('ShaderNodeAddShader')
nt.links.new(em.outputs[0],mix.inputs[0]);nt.links.new(coat.outputs[0],mix.inputs[1]);nt.links.new(mix.outputs[0],out.inputs[0])
em.inputs[1].default_value=.93
chrome=mat('Krom',(.68,.7,.72),.96,.13)
black=mat('Baskı',(.012,.018,.025),0,.54)
red=mat('Kırmızı',(.57,.009,.015),.17,.36)
ivory=mat('Etiket',(.91,.9,.85),0,.35)
rubber=mat('Kauçuk',(.026,.029,.03),0,.69)
blue=mat('Gece',(.015,.048,.09),.24,.55)
font=b.data.fonts.load('C:/Windows/Fonts/arialbd.ttf')
def label(txt,x,y,z,h,ma):
 c=b.data.curves.new(txt,'FONT');c.body=txt;c.font=font;c.align_x='CENTER';c.align_y='CENTER';c.size=h;c.materials.append(ma)
 o=b.data.objects.new(txt,c);s.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler[0]=math.pi/2
def bolt(x,y,z,r=.005):
 rod((x,y,z),(x,y-.0015,z),r*1.22,dark)
 rod((x,y-.0015,z),(x,y-.002,z),r,silver)
 angle=random.random()
 for u in (angle,angle+math.pi/2):
  box('Vida',(x,y-.0022,z),(r*1.2,.0005,r*.22),black,0).rotation_euler[1]=u
def pipe(pts,r,ma):
 c=b.data.curves.new('Boru','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4
 line=c.splines.new('POLY');line.points.add(len(pts)-1)
 for p,v in zip(line.points,pts):p.co=(*v,1)
 o=b.data.objects.new('Boru',c);s.collection.objects.link(o);c.materials.append(ma)
for o in list(s.objects):
 if o.type=='LIGHT' or o.name.startswith(('İkaz','Hoparlör','Yuva','Cylinder.0000')):b.data.objects.remove(o,do_unlink=True)
# Door heads and gaskets
for side in [-1,1]:
 x=side*.39
 box('Kapı üstü profil',(x,-.045,1.861),(.744,.026,.019),silver,.004)
 box('Kapı sızdırmazlık',(side*.022,-.044,.932),(.014,.017,1.86),dark,.004)
 box('Kapı kenar profili',(side*.037,-.042,.93),(.012,.013,1.85),silver,.003)
 for dx in (-.28,.28):bolt(x+dx,-.039,1.81)
 box('Etiket',(x,-.038,1.81),(.364,.002,.046),ivory,.0008)
 box('Uyarı',(x-.156,-.04,1.81),(.045,.002,.045),gold,.001)
 label('!',x-.156,-.0415,1.81,.046,black)
 label('KAPILARA YASLANMAYIN',x+.022,-.0395,1.81,.026,black)
 label('02' + ('A' if side<0 else 'B'),x+side*.224,-.039,1.81,.021,black)
 box('Pervaz',(side*.79,-.078,.94),(.021,.045,1.88),dark,.007)
 for z in [2.01,2.29]:
  bolt(side*.786,-.071,z,.007)
 for z in [2.304,1.819]:
  rod((side*.875,-.29,z-.022),(side*.875,-.29,z+.022),.023,silver)
  bolt(side*.875,-.314,z)
  rod((side*.875,-.086,z),(side*.875,-.066,z),.038,case)
 for dx in [-.295,.295]:
  box('Cam contası',(x+dx,-.068,.99),(.009,.009,1.4),dark,.003)
 box('Cam kenarı',(x,-.068,1.712),(.549,.01,.008),dark,.003)
 for i in range(3):
  box('Panel birleşimi',(side*(1.02+.55*i),-.073,2.104),(.004,.003,.49),rubber,.0006)
 box('Kilit',(side*.607,-.069,2.02),(.074,.009,.019),silver,.003)
 box('Kilit yuvası',(side*.607,-.075,2.02),(.042,.004,.007),dark,.002)
 for j in range(21):
  X=side*(.592+j*.006)
  box('Ses kanalı',(X,-.068,2.166),(.003,.003,.115-abs(j-10)**2*.00055),dark,.0014)
 box('Kapak çizgisi',(side*.69,-.068,1.995),(.25,.003,.002),rubber,.0005)
 for z in [1.956,2.346]:
  box('Kenar',(side*.414,-.06,z),(.827,.014,.006),dark,.001)
# Display mounting hardware
cy=panel.location.y;cz=panel.location.z
w=.27 if square else .48;h=.27 if square else .09
for a1 in [-1,1]:
 for a2 in [-1,1]:
  bolt(a1*(w+.016),cy,a2*(h+.015)+cz,.0034)
label('GÖKDERE   /   ULAŞIM',-w+.084,cy-.0004,cz-h-.013,.0105,ivory)
label('GD   2147',w-.042,cy-.0004,cz-h-.013,.011,ivory)
if square:
 box('Askı tabanı',(0,-.66,2.27),(.242,.103,.031),case,.007)
 for x in [-.066,.066]:
  bolt(x,-.703,2.32,.008)
 for side in [-1,1]:
  box('Kasa birleşimi',(side*.305,-.661,1.96),(.003,.004,.559),dark,.001)
  for i in range(28):
   box('Soğutma',(side*.306,-.645,2.01+i*.007),(.002,.024,.003),dark,.0009)
else:
 for i in range(2):box('Alt profil',(0,-.074,1.963+i*.009),(1.51,.016,.004),silver,.001)
# Ceiling and hanging hand grips
for x in [-1.46,-.71,.71,1.46]:
 box('Tavan ek yeri',(x,-1.3,2.409),(.005,2.5,.004),case,.001)
for y in [-.4,-1.35]:
 for d in [-.069,.069]:box('Difüzör',(0,y+d,2.364),(6,.008,.014),silver,.003)
rod((-2.8,-.78,2.265),(2.8,-.78,2.265),.016,chrome) if not square else None
for side in [-1,1]:
 x=side*(.665 if square else 1.01)
 if square:
  rod((x,-2.6,2.236),(x,-.22,2.236),.017,chrome)
  for y in [-.59,-1.19]:
   rod((x,y,2.24),(x,y,2.41),.014,silver)
   rod((x,y,2.379),(x,y,2.41),.032,case)
  y=-.93
  box('Kayış',(x,y,2.136),(.013,.046,.21),rubber,.005)
  rod((x,y-.032,2.236),(x,y+.032,2.236),.025,case)
  rod((x,y-.022,2.04),(x,y+.022,2.04),.023,gold)
  pts=[(x+.088*math.cos(i*math.pi/40),y+.025*math.cos(i*math.pi/40),1.947+.09*math.sin(i*math.pi/40)) for i in range(81)]
  pipe(pts,.014,gold)
 else:
  rod((x,-.78,2.26),(x,-.78,2.41),.016,silver)
# Reflected windows and light strips on opposite side
for j in range(-7,8):
 box('Karşı pencere',(j*1.09,-3.4,1.42),(.98,.06,1.46),glass,.022)
 box('Yansıma',(j*1.09,-3.35,1.64),(.89,.01,.15),mat('Yansıma ışığı',(.51,.71,.96),0,.4,.6),.004)
 rod((j*1.09+.51,-3.16,0),(j*1.09+.51,-3.16,2.43),.022,gold)
box('Yansıyan ışık',(0,-2.7,2.35),(10,.06,.043),glow)
def source(pos,target,power,length,width,tint):
 light(pos,target,power*.49,length);o=b.context.object;o.data.size_y=width;o.data.color=tint
source((0,-.415,2.351),(0,0,1.52),12,3.6,.084,(1,.84,.65))
source((0,-1.35,2.347),(0,-.7,1.24),15,3.9,.1,(1,.89,.73))
source((-1.84,-1.29,1.57),(0,0,1.8),39,1.3,1.18,(.66,.82,1))
source((1.75,-.91,1.28),(0,0,1.8),16,1.7,.71,(1,.78,.52))
source((0,-2.62,1.05),(0,0,1.82),11,2.6,.56,(.68,.78,1))
source((.84,-.65,.78),(0,-1,2.4),7,1.5,.65,(1,.88,.67))


b.ops.object.camera_add()
cam=b.context.object;s.camera=cam
b.context.view_layer.update()
if qa_check: print('TEST',qa_check.run(objects=['Panel'],profile='render'))
print('SCENE',len(s.objects),len(b.data.materials),panel.dimensions[:],sum(len(o.data.polygons)*2 for o in s.objects if o.type=='MESH'))
for id,loc,tgt,lens in [('seyir', (-0.11, -2.48, 1.59), (0, -0.66, 1.935), 39), ('sol', (0.88, -2.25, 1.51), (0, -0.66, 1.93), 38)]:
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens
 cam.data.dof.use_dof=True;cam.data.dof.focus_object=panel;cam.data.dof.aperture_fstop=3.2
 tex.image=b.data.images.load(str(Path('png',id+'.png').resolve()))
 s.render.filepath=str(Path('arac',id+'.png').resolve())
 b.ops.render.render(write_still=True)


