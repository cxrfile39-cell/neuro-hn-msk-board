#!/usr/bin/env python3
"""放射重點筆記補充：把「放射重點筆記」（radiology-board/handbook）對應章節中，本筆記還沒有的條目，
連同來源寫成 rad_<頁>.py、rad_refs.json、rad_web_refs.json，由 build.py 併入成一章「放射重點筆記補充」。

- 對應關係在同資料夾的 rad_sync.json：{"頁": {"files": [本筆記內容檔...], "chapters": [放射筆記章節 id...]}}
- 已收錄判斷：文字（表格則比表頭與內容）正規化後相同，或相似度 ≥ 0.85（措辭小改視為已有）。
  本筆記之後自己寫進同樣內容時，下次同步就會從補充章移除，不會重複。
- 條目與來源原樣複製自放射重點筆記，不改寫。
- 由 GitHub Actions 每週一執行（.github/workflows/rad-sync.yml）；產生的 rad_* 檔不要手動修改。

用法：python3 handbook/rad_sync.py [--src 放射筆記 handbook 資料夾]（預設從 GitHub 讀取最新版）
"""
import difflib, json, pathlib, re, sys, urllib.request

D = pathlib.Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/cxrfile39-cell/radiology-board/main/handbook/"
THRESH = 0.85


def read_src(name, src):
    if src:
        return (pathlib.Path(src) / name).read_text("utf-8")
    with urllib.request.urlopen(RAW + name, timeout=60) as r:
        return r.read().decode("utf-8")


def load_ch(texts):
    ns = {}
    for t in texts:
        exec(t, ns)
    return ns["CH"]


def text_of(i):
    if isinstance(i, dict):
        return " ".join(i["head"]) + " " + " ".join(" ".join(r) for r in i["rows"]) + " " + i.get("cap", "")
    return i[0]


def norm(t):
    return re.sub(r"\W+", "", t.lower())


def refs_of(i):
    if isinstance(i, dict):
        return list(i["refs"])
    return [r for grp in i[1].split("|") for r in grp.split()]


def rename_refs(i, ren):
    if not ren:
        return i
    if isinstance(i, dict):
        return dict(i, refs=[ren.get(r, r) for r in i["refs"]])
    return (i[0], " | ".join(" ".join(ren.get(r, r) for r in g.split()) for g in i[1].split("|")))


def main():
    src = sys.argv[sys.argv.index("--src") + 1] if "--src" in sys.argv else None
    cfg = json.loads((D / "rad_sync.json").read_text("utf-8"))
    rad = {c["id"]: c for c in load_ch([read_src("content_a.py", src), read_src("content_b.py", src)])}
    rref = json.loads(read_src("refs.json", src))
    rweb = json.loads(read_src("web_refs.json", src))
    own_ref = json.loads((D / "refs.json").read_text("utf-8"))
    own_web = json.loads((D / "web_refs.json").read_text("utf-8"))
    need_ref, need_web, report = {}, {}, []

    for page, pc in cfg.items():
        own = load_ch([(D / f).read_text("utf-8") for f in pc["files"]])
        own_items = [text_of(i) for c in own for _, its in c["secs"] for i in its]
        own_norm = {norm(t) for t in own_items}
        own_low = [t.lower() for t in own_items]

        def present(i):
            t = text_of(i)
            if norm(t) in own_norm:
                return True
            a = t.lower()
            for b in own_low:
                sm = difflib.SequenceMatcher(None, a, b)
                if sm.real_quick_ratio() >= THRESH and sm.quick_ratio() >= THRESH and sm.ratio() >= THRESH:
                    return True
            return False

        secs, n_all, n_add = [], 0, 0
        for cid in pc["chapters"]:
            if cid not in rad:
                sys.exit(f"放射重點筆記找不到章節 {cid}")
            for title, items in rad[cid]["secs"]:
                add = []
                for i in items:
                    n_all += 1
                    if present(i):
                        continue
                    ren = {}
                    for r in refs_of(i):
                        if r.startswith("W_"):
                            v = rweb.get(r)
                            if v is None:
                                sys.exit(f"放射筆記來源不存在：{r}")
                            if r in own_web and own_web[r].get("u") != v.get("u"):
                                ren[r] = r + "_RB"          # 同代號但不同網頁：改名避免混淆
                                need_web[r + "_RB"] = v
                            elif r not in own_web:
                                need_web[r] = v
                        else:
                            if r not in rref:
                                sys.exit(f"放射筆記來源不存在：{r}")
                            if r not in own_ref:
                                need_ref[r] = rref[r]
                    add.append(rename_refs(i, ren))
                if add:
                    secs.append((title, add))
                    n_add += len(add)
        ch = None
        if secs:
            ch = {"id": "radsync", "name": "放射重點筆記補充 From Radiology notes",
                  "note": "以下是「放射重點筆記」對應章節中、本筆記尚未收錄的條目，每週一自動同步；"
                          "條目與來源原樣取自放射重點筆記。本筆記之後寫入相同內容時，會自動從這裡移除。",
                  "secs": secs}
        out = ("# 由 rad_sync.py 自動產生，請勿手動修改。\n"
               f"# 來源：放射重點筆記 {', '.join(pc['chapters'])}；共 {n_all} 條，本筆記未收錄 {n_add} 條。\n"
               "RAD_CH = " + repr(ch) + "\n")
        (D / f"rad_{page}.py").write_text(out, "utf-8")
        report.append(f"{page}: 放射筆記 {n_all} 條，補充 {n_add} 條")

    (D / "rad_refs.json").write_text(json.dumps(dict(sorted(need_ref.items())), ensure_ascii=False, indent=1) + "\n", "utf-8")
    (D / "rad_web_refs.json").write_text(json.dumps(dict(sorted(need_web.items())), ensure_ascii=False, indent=1) + "\n", "utf-8")
    print("\n".join(report) + f"\n新增來源：PubMed {len(need_ref)} 筆、網頁 {len(need_web)} 筆")


if __name__ == "__main__":
    main()
