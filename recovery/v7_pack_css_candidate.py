import sys
from pathlib import Path
root=Path(sys.argv[1])
p=root/'app/library/[pack]/page.tsx';s=p.read_text()
old='import "@winkfold/avatars/styles.css";'
assert s.count(old)==1
s=s.replace(old,'import { ALL_AVATARS, buildAvatarStylesheet } from "@winkfold/avatars/core";')
old='    <main className="wf-docs wf-lib-page">\n      <JsonLd data={jsonLd} />'
assert s.count(old)==1
s=s.replace(old,'''    <main className="wf-docs wf-lib-page">
      <style>{buildAvatarStylesheet(ALL_AVATARS.filter(item => item.pack === pack.id || otherPacks.some(other => other.sampleId === item.id)), { motions: ["auto", "hover", "always"], interactive: true })}</style>
      <JsonLd data={jsonLd} />''')
p.write_text(s)
print('V7_PATCH pack-scoped avatar stylesheet, fixed pack and cross-pack sample IDs')
