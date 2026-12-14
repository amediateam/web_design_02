import sys,subprocess
from pathlib import Path
mode=sys.argv[1]
root=Path(sys.argv[2])
def edit(path,old,new,n=1):
    f=root/path;s=f.read_text()
    if s.count(old)!=n:raise RuntimeError(f'{path}: expected {n} matches, got {s.count(old)}')
    f.write_text(s.replace(old,new))
if mode=='physics':
    p='components/physics-field.tsx'
    (root/p).write_bytes(subprocess.check_output(['git','-C',str(root),'show','1b8700e95435d5064203c0f01656d0d031bea5d3:'+p]))
elif mode in ('svg','docs'):
    # Only non-interactive examples; keep interactive card, reaction and pointer behavior intact.
    if mode=='svg':
        p='components/library-showcase.tsx'
        edit(p,'import Avatar from "@winkfold/avatars";','import Avatar from "@winkfold/avatars";\nimport StaticAvatar from "@winkfold/avatars/server";')
        edit(p,'<Avatar\n                          avatar={id}','<StaticAvatar\n                          avatar={id}')
    p='components/docs-demos.tsx'
    edit(p,'import Avatar, { type ProfileReaction } from "@winkfold/avatars";','import Avatar, { type ProfileReaction } from "@winkfold/avatars";\nimport StaticAvatar from "@winkfold/avatars/server";')
    edit(p,'<Avatar name="Alex" variant={option} size={32} motion="hover" embedStyles={false} role="presentation" />','<StaticAvatar name="Alex" variant={option} size={32} motion="hover" embedStyles={false} role="presentation" />')
elif mode=='css':
    p='app/library/library.css'
    edit(p,'  min-width: 0;\n}\n.wf-lib-card-stage','  min-width: 0; contain: layout style;\n}\n.wf-lib-card-stage')
else:raise RuntimeError(mode)
print('V5_PATCH',mode,flush=True)
