from pathlib import Path
import sys
root=Path(sys.argv[1]);p=root/'app/layout.tsx';s=p.read_text()
old='  variable: "--font-hand",\n  display: "swap",'
assert s.count(old)==1
p.write_text(s.replace(old,old+'\n  preload: false,'))
print('V6_PATCH caveat noncritical font preload only')
