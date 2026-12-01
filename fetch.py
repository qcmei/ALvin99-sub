import urllib.request
import re
import base64

URLS = [
    "https://alvin9999.com/v2ray%e5%85%8d%e8%b4%b9%e8%b4%a6%e5%8f%b7/",
    "https://gitlab.com/zhifan999/fq/-/wikis/ss%E5%85%8D%E8%B4%B9%E8%B4%A6%E5%8F%B7",
    "https://alvin9999.com/ss%e5%85%8d%e8%b4%b9%e8%b4%a6%e5%8f%b7/",
    "https://gitlab.com/zhifan999/fq/-/wikis/v2ray%E5%85%8D%E8%B4%B9%E8%B4%A6%E5%8F%B7",
]

NODE_PATTERN = re.compile(r'(?:vmess|vless|trojan|ss|ssr|hy2|hysteria2|tuic|anytls)://[^\s<>"\'`]+')

nodes = set()
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

for url in URLS:
    try:
        req = urllib.request.Request(url, headers=headers)
        html = urllib.request.urlopen(req, timeout=15).read().decode('utf-8', errors='ignore')
        found = NODE_PATTERN.findall(html)
        for node in found:
            clean_node = node.replace('&amp;', '&').strip()
            nodes.add(clean_node)
        print(f"成功扫描: {url}，找到 {len(found)} 个节点")
    except Exception as e:
        print(f"抓取 {url} 失败: {e}")

if nodes:
    raw_text = "\n".join(sorted(nodes))
    b64_sub = base64.b64encode(raw_text.encode('utf-8')).decode('utf-8')
    with open("sub.txt", "w", encoding="utf-8") as f:
        f.write(b64_sub)
    print(f"全部完成！共写入 {len(nodes)} 个不重复节点。")
else:
    print("未提取到节点，请检查网址。")
