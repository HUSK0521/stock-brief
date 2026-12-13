# -*- coding: utf-8 -*-
"""把 tradelab.json 烤進樣板，並產出前端輪詢用的 meta.json。

    python export_tradelab.py && python build_tradelab.py
"""
import json, os, shutil, sys

TEMPLATE = "tradelab.template.html"
DATA = "tradelab.json"
OUT = "tradelab.html"
DOCS = "docs"
HOME = "index.html"   # 自架站首頁就是 TradeLab；早報在 brief.html

# 早報只有自架站有，連結只注入 docs/ 那份（artifact 版沒有 brief.html）
BRIEF_LINK = '<nav><a href="brief.html">台股訊號早報 ↗</a></nav>'
# 舊網址 tradelab.html 可能被貼在別處：轉到首頁，保留 #分頁
REDIRECT = ('<!doctype html><meta charset="utf-8"><title>TradeLab</title>'
            '<link rel="canonical" href="./"><meta http-equiv="refresh" content="0; url=./">'
            '<script>location.replace("./"+location.hash)</script>'
            '<a href="./">TradeLab 已搬到首頁</a>\n')

# 自架站用的分頁圖標。artifact 版的圖標是發布時另外指定的，
# 所以只注入到 docs/ 那份，避免覆蓋掉它。
FAVICON = ('<meta charset="utf-8"><link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAzMiAzMiI+PGRlZnM+PGxpbmVhckdyYWRpZW50IGlkPSJnIiB4MT0iMCIgeTE9IjAiIHgyPSIxIiB5Mj0iMSI+PHN0b3Agb2Zmc2V0PSIwIiBzdG9wLWNvbG9yPSIjNEM3REYwIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjOEI1Q0Y2Ii8+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+PHJlY3Qgd2lkdGg9IjMyIiBoZWlnaHQ9IjMyIiByeD0iNyIgZmlsbD0idXJsKCNnKSIvPjxwYXRoIGQ9Ik05IDExLjVoMTRNMTYgMTEuNVYyMyIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjMuNCIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIi8+PC9zdmc+">')


def main():
    for f in (TEMPLATE, DATA):
        if not os.path.exists(f):
            sys.exit(f"缺少 {f}")

    with open(DATA, encoding="utf-8") as f:
        d = json.load(f)
    if not d.get("stocks"):
        sys.exit("tradelab.json 沒有任何股票，不要發布")

    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    html = html.replace("__DATA__", json.dumps(d, ensure_ascii=False, separators=(",", ":")))
    if "__DATA__" in html:
        sys.exit("樣板替換失敗")

    os.makedirs(DOCS, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    site = html.replace('<nav id="nav"></nav>', '<nav id="nav"></nav>' + BRIEF_LINK, 1)
    if BRIEF_LINK not in site:
        sys.exit("早報連結注入失敗")
    with open(os.path.join(DOCS, HOME), "w", encoding="utf-8") as f:
        f.write(FAVICON + "\n" + site)
    with open(os.path.join(DOCS, OUT), "w", encoding="utf-8") as f:
        f.write(REDIRECT)
    shutil.copy(DATA, os.path.join(DOCS, DATA))

    # 前端每分鐘輪詢這個小檔判斷有沒有更新，有變才去抓 1MB 的主檔
    meta = {"asof": d["asof"], "generated": d["generated"], "universe": d["universe"]}
    for path in ("meta.json", os.path.join(DOCS, "meta.json")):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False)

    print(f"{OUT}  {os.path.getsize(OUT)/1024/1024:.2f} MB  "
          f"{len(d['stocks'])} 檔 / 資料日 {d['asof']}")


if __name__ == "__main__":
    main()
