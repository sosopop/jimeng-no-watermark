import sys, re, requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

def get_no_watermark_url(share_url):
    """从即梦分享链接获取无水印视频下载地址"""
    r = requests.head(share_url, allow_redirects=False, headers=UA)
    item_id = re.search(r"[?&]id=(\d+)", r.headers.get("Location", "")).group(1)
    resp = requests.post(
        "https://jimeng.jianying.com/mweb/v1/get_item_info",
        json={"published_item_id": item_id},
        headers=UA
    ).json()
    return resp["data"]["video"]["origin_video"]["video_url"]

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else input("Enter share URL: ")
    print(get_no_watermark_url(url))
