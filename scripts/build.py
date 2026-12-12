import argparse
import csv
import io
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "chat": "Chat assistants", "research": "Search & research",
    "documents": "Documents & knowledge", "writing": "Writing & proofreading",
    "presentations": "Presentations", "coding": "Coding assistants",
    "app-builders": "App & website builders", "automation": "Automation & agents",
    "images": "Images & design", "video": "Video & avatars", "voice": "Voice & audio",
    "transcription": "Transcription & dictation", "music": "Music generation",
}
ACCESS = {"local": "LOCAL", "self-host": "SELF-HOST", "byok": "BRING A MODEL", "free-tier": "FREE TIER"}

def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")

def anchor(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")

def tool_link(e):
    return f"[{e['name']}]({e['url']})"

def replace_block(text, name, value):
    pattern = re.compile(rf"<!-- {name}:start -->.*?<!-- {name}:end -->", re.S)
    assert len(pattern.findall(text)) == 1, f"Missing/duplicate marker: {name}"
    return pattern.sub(lambda _: f"<!-- {name}:start -->\n{value}\n<!-- {name}:end -->", text)

def generate():
    data = json.loads((ROOT/"data/catalog.json").read_text(encoding="utf-8"))
    entries = data["tools"]
    assert entries, "Empty catalog"
    ids, urls = set(), set()
    for e in entries:
        for key in ("id","name","category","replaces","url","access","summary","requirements","caveat","sources","verified_on"):
            assert e.get(key), f"{e.get('id')}: missing {key}"
        assert e["id"] not in ids, f"Duplicate slug: {e['id']}"
        assert e["url"].rstrip("/") not in urls, f"Duplicate official URL: {e['url']}"
        ids.add(e["id"]); urls.add(e["url"].rstrip("/"))
        assert re.fullmatch(r"[a-z0-9-]+",e["id"]), e["id"]
        assert e["category"] in CATEGORIES and e["access"] in ACCESS, e["id"]
        assert e["url"].startswith("https://") and all(u.startswith("https://") for u in e["sources"]), e["id"]
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}",e["verified_on"]), e["id"]
        assert isinstance(e["replaces"],list) and len(set(e["replaces"]))==len(e["replaces"]), e["id"]
    order = list(CATEGORIES)
    entries = sorted(entries,key=lambda e:(order.index(e["category"]),e["name"].casefold()))
    products = sorted({p for e in entries for p in e["replaces"]}, key=str.casefold)
    counts = Counter(e["category"] for e in entries)
    used_cats = {k:v for k,v in CATEGORIES.items() if counts[k]}
    stats = f"{len(entries)} tools · {len(products)} paid-product workflows · {len(used_cats)} categories · [JSON](data/catalog.json) / [CSV](data/catalog.csv)"
    nav = " · ".join(f"[{v}](#{k})" for k,v in used_cats.items())
    rows = []
    for cat, title in used_cats.items():
        rows += [f'<a name="{cat}"></a>',f"\n## {title}\n","| Tool & task | Subscription workflow | Free path & setup | Practical limitation |","|---|---|---|---|"]
        for e in [x for x in entries if x["category"]==cat]:
            task = f"{tool_link(e)}<br>{cell(e['summary'])}"
            route = f"**{ACCESS[e['access']]}**<br>{cell(e['requirements'])}"
            note = f"{cell(e['caveat'])} [Docs]({e.get('start_url') or e['sources'][0]})"
            rows.append(f"| {task} | {cell(', '.join(e['replaces']))} | {route} | {note} |")
        rows.append("")
    readme=(ROOT/"README.md").read_text(encoding="utf-8")
    readme=replace_block(readme,"stats",stats)
    readme=replace_block(readme,"navigation",nav)
    readme=replace_block(readme,"catalog","\n".join(rows))
    index=["# Find your subscription\n","Choose the paid product whose workflow you want to replace. Matches cover the tasks described, with no promise of identical models, output quality, or every feature.\n","[Full catalog](README.md) · [Starting routes](START-HERE.md)\n"," · ".join(f"[{p}](#replace-{anchor(p)})" for p in products)+"\n"]
    for p in products:
        index += [f'<a name="replace-{anchor(p)}"></a>',f"\n## {p}\n","| Alternative | Workflow | Route | What to watch |","|---|---|---|---|"]
        for e in entries:
            if p in e["replaces"]:
                index.append(f"| {tool_link(e)} | {cell(e['summary'])} | {ACCESS[e['access']]} | {cell(e['caveat'])} |")
        index.append("")
    sources=["# Sources & credits\n","Discovery started with [nopaywall.io alternatives](https://nopaywall.io/alternatives). Entries were selected and described using official repositories, documentation, or pricing pages. Descriptions here are original curation; upstream code, text, models, and branding remain with their authors.\n",f"Source review: **{data['source_review_date']}**. This verifies what the documentation says, not a successful installation, generated output, availability in every country, or complete feature parity. Quotas and licenses can change.\n","## Per-tool evidence\n","| Tool | Official evidence | Review date |","|---|---|---|"]
    for e in entries:
        evidence=" · ".join(f"[Source {i+1}]({u})" for i,u in enumerate(e["sources"]))
        sources.append(f"| {tool_link(e)} | {evidence} | {e['verified_on']} |")
    sources += ["\n## Selection\n","Retired, deprecated, and paid-only recommendations were omitted during source review. Temporary trials are not treated as ongoing free access. Source-available licenses and model-weight restrictions are identified in the relevant records. No referral links or unofficial downloads are included.\n","## Ownership\n","This collection is maintained by [beamnxw](https://github.com/beamnxw). Linked projects are independent, with no implied affiliation or endorsement. The repository license covers its original curation and scripts; it does not relicense upstream tools or model weights.\n"]
    out=io.StringIO(newline="")
    writer=csv.writer(out)
    keys=["id","name","category","replaces","url","access","summary","requirements","caveat","sources","verified_on"]
    writer.writerow(keys)
    for e in entries:
        writer.writerow(["; ".join(e[k]) if isinstance(e[k],list) else e[k] for k in keys])
    return {"README.md":readme,"REPLACEMENTS.md":"\n".join(index),"SOURCES.md":"\n".join(sources),"data/catalog.csv":out.getvalue()}, {"tools":len(entries),"products":len(products),"categories":len(used_cats),"sources":sum(len(e["sources"]) for e in entries)}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    files,stats=generate()
    stale=[]
    for name,content in files.items():
        path=ROOT/name
        if args.check:
            if not path.exists() or path.read_bytes()!=content.encode("utf-8"): stale.append(name)
        else:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    if stale: raise SystemExit("Generated files are stale: "+", ".join(stale))
    # Local links must resolve, including assets after the design stage.
    for path in ROOT.glob("*.md"):
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)",path.read_text(encoding="utf-8")):
            if target.startswith(("https://","http://","#","../../")): continue
            assert (path.parent/target.split("#")[0]).exists(), f"Broken local link in {path.name}: {target}"
    print(("PASS " if args.check else "BUILT ")+json.dumps(stats))
if __name__=="__main__": main()

