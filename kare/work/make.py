from pathlib import Path as P
s=P('../work/tram.py').read_text()
s=s[:s.index("box('Kasa'")]+"""box('Askı',(0,-.66,2.32),(.19,.085,.21),silver,.012)
box('Tavan bağlantısı',(0,-.66,2.39),(.31,.17,.05),case,.012)
box('Kasa',(0,-.66,1.96),(.612,.09,.612),case,.022)
box('Çerçeve',(0,-.707,1.96),(.589,.013,.589),dark,.006)
panel=box('Panel',(0,-.714,1.96),(.54,.003,.54),dark,0)
"""+s[s.index('a=b.data.materials.new(\'Gösterge'):];s=s.replace('co.x/.96','co.x/.54').replace('co.z/.18','co.z/.54').replace('0,-.113,2.052','0,-.714,1.676').replace('0,-1.84,1.65),(0,0,2.02),37','0,-2.15,1.65),(0,-.66,1.96),38').replace('.83,-1.55,1.56),(0,0,2.02),36','.76,-2.05,1.56),(0,-.66,1.96),36')
P('work/tram.py').write_text(s)
