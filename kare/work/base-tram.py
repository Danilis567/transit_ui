import bpy as b, math,sys,os
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,r'C:\Users\Danil\.codex\skills\blender-asset-qa\scripts')
import qa_check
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
b.ops.object.camera_add()
cam=b.context.object;s.camera=cam
b.context.view_layer.update()
print('TEST',qa_check.run(objects=['Panel'],profile='render'))
print('SCENE',len(s.objects),len(b.data.materials),panel.dimensions[:],sum(len(o.data.polygons)*2 for o in s.objects if o.type=='MESH'))
for id,loc,tgt,lens in [('seyir',(0,-2.15,1.65),(0,-.66,1.96),38),('sol',(.76,-2.05,1.56),(0,-.66,1.96),36)]:
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens
 tex.image=b.data.images.load(str(Path('png',id+'.png').resolve()))
 s.render.filepath=str(Path('arac',id+'.png').resolve())
 b.ops.render.render(write_still=True)

