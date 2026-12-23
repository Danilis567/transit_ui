from pathlib import Path as P
import html
s=P('work/base.html').read_text(encoding='utf-8-sig').replace('PALET',P('assets/renk.json').read_text(encoding='utf-8-sig')).replace('55+i*36','190-i*36').replace('132px','132px').replace('1.25;font-weight:700','160px;font-weight:750')
s=s.replace('NOTLAR',''.join('<details><summary>'+f.read_text(encoding='utf-8-sig').splitlines()[0].strip('# ')+'</summary><a download href="'+f.as_posix()+'">Belgeyi indir ↓</a><pre>'+html.escape(f.read_text(encoding='utf-8-sig').split('\n',1)[1])+'</pre></details>' for f in sorted(P('docs').glob('*.md'))))
P('brand.html').write_text(s,encoding='utf8')
