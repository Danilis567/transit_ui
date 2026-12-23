from pathlib import Path
p=Path('work/tram.py')
s=p.read_text()
s=s[:s.index('for loop in panel')] + '''face=next(f for f in panel.data.polygons if f.normal.y<-.9)
uv=panel.data.uv_layers.active.data
points=[uv[i].uv.copy() for i in face.loop_indices]
u=min(q.x for q in points);v=min(q.y for q in points)
for i in face.loop_indices:
 co=panel.data.vertices[panel.data.loops[i].vertex_index].co
 uv[i].uv=(u+.25*(co.x/.96+.5),v+.25*(co.z/.18+.5))
coord=nt.nodes.new('ShaderNodeTexCoord')
mapping=nt.nodes.new('ShaderNodeMapping')
mapping.inputs['Scale'].default_value=(4,4,1)
mapping.inputs['Location'].default_value=(-4*u,-4*v,0)
nt.links.new(coord.outputs['UV'],mapping.inputs[0]);nt.links.new(mapping.outputs[0],tex.inputs[0])
panel.data.materials.append(dark)
for f in panel.data.polygons:f.material_index=0 if f.index==face.index else 1
''' +s[s.index("box('Işık'"):]
p.write_text(s)
Path('work/test.py').write_text(s.replace("Path('png',id+'.png')","Path('work/check.png')").replace("Path('arac',id+'.png')","Path('work',id+'.png')").replace('percentage=100','percentage=33').replace('samples=12','samples=3'))
