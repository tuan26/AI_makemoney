"""Dựng SVG và ảnh xem trước. Dùng: python3 build.py [tên ...]"""
import pathlib
import subprocess
import sys
import scenes

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOT = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1600,height:1200}});
for(const f of process.argv.slice(1)){const [i,o,w,h]=f.split('|');await p.setViewportSize({width:+w,height:+h});
await p.setContent('<body style="margin:0"><img style="width:100vw;display:block" src="data:image/svg+xml;base64,'+require('fs').readFileSync(i).toString('base64')+'">');
await p.waitForTimeout(150);await p.screenshot({path:o});}await b.close()})()"""


def main(names):
    jobs = []
    (ROOT / "svg").mkdir(exist_ok=True)
    (ROOT / "preview").mkdir(exist_ok=True)
    for file, fn in scenes.ALL.items():
        if names and file not in names:
            continue
        art = fn()
        out = ROOT / "svg" / f"{file}.svg"
        out.write_text(art.svg())
        jobs.append(f"{out}|{ROOT / 'preview' / (file + '.png')}|1200|{1200 * art.h // art.w}")
        print(file, round(out.stat().st_size / 1024), "KB")
    subprocess.run(["node", "-e", SHOT, "--", *jobs], check=True)


if __name__ == "__main__":
    main(sys.argv[1:])
