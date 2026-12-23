from pathlib import Path as P
for square in (False,True):
 root=P('kare' if square else '.')
 base=root/'work/base-tram.py'
 if not base.exists():base.write_text((root/'work/tram.py').read_text())
 s=base.read_text().replace('b.ops.object.camera_add()',P('work/realism.py').read_text()+'\nb.ops.object.camera_add()')
 a=s.index('for id,loc');b=s.index(' cam.location=loc',a)
 views=[('seyir',(-.11,-2.48,1.59),(0,-.66,1.935),39),('sol',(.88,-2.25,1.51),(0,-.66,1.93),38)] if square else [('seyir',(-.09,-1.93,1.63),(0,0,2.014),37),('sol',(.91,-1.78,1.6),(.02,0,1.985),36)]
 s=s[:a]+'for id,loc,tgt,lens in '+repr(views)+':\n'+s[b:]
 s=s.replace(' tex.image=',""" cam.data.dof.use_dof=True;cam.data.dof.focus_object=panel;cam.data.dof.aperture_fstop=3.2
 tex.image=""")
 (root/'work/tram.py').write_text(s)
 (root/'work/test-real.py').write_text(s.replace('percentage=100','percentage=34').replace('samples=36','samples=4').replace("Path('arac',id","Path('work',id"))
