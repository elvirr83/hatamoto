import argparse, json, pathlib, subprocess
p=argparse.ArgumentParser()
p.add_argument("--apply",action="store_true")
p.add_argument("--binary",default="hatamoto")
a=p.parse_args()
rows=json.loads(pathlib.Path(__file__).with_name("articles.json").read_text())
for row in rows:
    cmd=[a.binary,"entity","create","--schema","blog","--name",row["title"],"--slug",row["slug"],"--attributes",json.dumps({k:row[k] for k in ("title","excerpt","content")},ensure_ascii=False)]
    print(row["slug"],row["category"],flush=True)
    if a.apply:
        subprocess.run(cmd,check=True)
if not a.apply:
    print("Dry run only. Use --apply on a fresh test database to create drafts.")
