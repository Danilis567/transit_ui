from pathlib import Path
f=Path('src/screens.css')
s=f.read_text().split('.screen.seyir .big')[0].replace('letter-spacing:-.025em','letter-spacing:-.012em').replace('letter-spacing:-.045em;line-height:156px','letter-spacing:-.033em').replace('font:var(--info);color:white','font:var(--code);color:white').replace('750 80px/96px Inter','var(--line)').replace('text-align:right;font:var(--sign)','text-align:right;font:var(--time)').replace('.clock div{font:var(--info)}','.clock div{font:var(--temperature);color:var(--muted)}').replace('font-weight:800','font-weight:760').replace('letter-spacing:-.035em','letter-spacing:-.025em').replace('top:9px','top:5px')
s+=""".screen.seyir .big{font:var(--next);letter-spacing:-.03em}
.screen .heading>div:first-child,.screen .direction>div{color:var(--muted);letter-spacing:.045em;text-transform:uppercase}
.screen .direction div div{color:var(--ink);text-transform:none}
.screen .door>div{font-weight:560}
.screen .notice,.screen .exit{letter-spacing:-.022em}
.screen .notice div{font:var(--code);font-weight:590;letter-spacing:-.015em}
.screen .detail{font-weight:560;letter-spacing:0}
.screen .features{font-family:Inter;font-weight:650;letter-spacing:-.035em}
"""
f.write_text(s)
