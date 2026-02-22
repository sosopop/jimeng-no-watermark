import sys, re, os, requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

def get_no_watermark_url(share_url):
    r = requests.head(share_url, allow_redirects=False, headers=UA)
    item_id = re.search(r"[?&]id=(\d+)", r.headers.get("Location", "")).group(1)
    resp = requests.post(
        "https://jimeng.jianying.com/mweb/v1/get_item_info",
        json={"published_item_id": item_id},
        headers=UA
    ).json()
    return item_id, resp["data"]["video"]["origin_video"]["video_url"]

def download(share_urls, outdir="downloads"):
    os.makedirs(outdir, exist_ok=True)
    total = len(share_urls)
    for i, url in enumerate(share_urls):
        try:
            item_id, vurl = get_no_watermark_url(url.strip())
            outpath = os.path.join(outdir, f"{item_id}.mp4")
            print(f"[{i+1}/{total}] Downloading {item_id}...", flush=True)
            r = requests.get(vurl, headers=UA, stream=True)
            with open(outpath, "wb") as f:
                for chunk in r.iter_content(8192):
                    f.write(chunk)
            size_mb = os.path.getsize(outpath) / 1024 / 1024
            print(f"  Done: {size_mb:.1f} MB")
        except Exception as e:
            print(f"  Failed: {e}")
    print("All done!")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        urls = sys.argv[1:]
    else:
        print("Paste share URLs (one per line, empty line to finish):")
        urls = []
        while True:
            line = input()
            if not line.strip():
                break
            urls.append(line.strip())
    download(urls)
