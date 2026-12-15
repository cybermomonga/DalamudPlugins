"""各プラグインの最新リリースの manifest から repo.json を作り直す"""
import json, urllib.request

OWNER = "cybermomonga"
PLUGINS = ["Birkin", "PerfOverlay", "SalvageCourier", "DresserTidy"]

out = []
for name in PLUGINS:
    base = f"https://github.com/{OWNER}/{name}/releases/latest/download"
    try:
        with urllib.request.urlopen(f"{base}/{name}.json") as r:
            m = json.loads(r.read().decode("utf-8-sig"))
    except Exception as e:
        print(f"skip {name}: {e}")
        continue
    zip_url = f"{base}/latest.zip"
    m.update({
        "RepoUrl": f"https://github.com/{OWNER}/{name}",
        "IconUrl": f"https://raw.githubusercontent.com/{OWNER}/DalamudPlugins/main/images/{name}.png",
        "DownloadLinkInstall": zip_url,
        "DownloadLinkUpdate": zip_url,
        "DownloadLinkTesting": zip_url,
        "IsHide": False,
        "IsTestingExclusive": False,
    })
    out.append(m)
    print(f"ok {name} {m.get('AssemblyVersion')}")

with open("repo.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
