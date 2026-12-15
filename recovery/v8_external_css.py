sample_js="{\"doodles\":\"doodles/winking\",\"blocks\":\"blocks/bright-eyed\",\"profiles\":\"profiles/blue-boater\",\"bloom\":\"bloom/chuckle\",\"stamps\":\"stamps/wink\",\"pixels\":\"pixels/beret\"}"
import sys
from pathlib import Path
root=Path(sys.argv[1])
p=root/'scripts/prepare-art.mjs';s=p.read_text()
old='// 5. Pack the full library (dist + types + styles + catalog) into public/downloads'
assert s.count(old)==1
s=s.replace(old,'''// V8: content-addressed scoped CSS; exact existing engine output and sample IDs.
const { ALL_AVATARS, buildAvatarStylesheet } = await import("../packages/avatars/dist/core.js");
const sampleByPack = SAMPLE_PLACEHOLDER;
const cssManifest = {};
await mkdir(path.join(output, "styles"), { recursive: true });
for (const pack of Object.keys(sampleByPack)) {
  const samples = Object.entries(sampleByPack).filter(([id]) => id !== pack).map(([, id]) => id);
  const css = buildAvatarStylesheet(ALL_AVATARS.filter(item => item.pack === pack || samples.includes(item.id)), { motions: ["auto", "hover", "always"], interactive: true });
  const hash = createHash("sha256").update(css).digest("hex").slice(0, 24);
  const file = pack + "-" + hash + ".css";
  await writeFile(path.join(output, "styles", file), css);
  cssManifest[pack] = "/art/styles/" + file;
}
await writeFile(path.join(output, "pack-styles.json"), JSON.stringify(cssManifest));
'''.replace('SAMPLE_PLACEHOLDER',sample_js)+old)
p.write_text(s)
p=root/'app/library/[pack]/page.tsx';s=p.read_text()
assert s.count('import "@winkfold/avatars/styles.css";')==1
s=s.replace('import "@winkfold/avatars/styles.css";','import packStyles from "@/public/art/pack-styles.json";')
old='    <main className="wf-docs wf-lib-page">\n      <JsonLd data={jsonLd} />'
assert s.count(old)==1
s=s.replace(old,'''    <main className="wf-docs wf-lib-page">
      <link rel="stylesheet" href={packStyles[pack.id]} precedence="default" />
      <JsonLd data={jsonLd} />''')
p.write_text(s)
p=root/'next.config.mjs';s=p.read_text()
old='    if (!artVersion) return rules;'
assert s.count(old)==1
s=s.replace(old,'''    rules.push({ source: "/art/styles/:file([a-z]+-[0-9a-f]{24}\\\\.css)", headers: [
      { key: "Cache-Control", value: "public, max-age=31536000, immutable" },
      { key: "X-Content-Type-Options", value: "nosniff" },
    ] });
'''+old)
p.write_text(s)
print('V8_PATCH external content-addressed pack CSS')
