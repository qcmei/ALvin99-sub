import urllib.request
import re
import base64

# 填入你确认能提取到节点明文的镜像或网页源地址
URLS = [
    "https://alvin9999.com/v2ray%e5%85%8d%e8%b4%b9%e8%b4%a6%e5%8f%b7/",
    "https://gitlab.com/zhifan999/fq/-/wikis/ss%E5%85%8D%E8%B4%B9%E8%B4%A6%E5%8F%B7",
    "https://alvin9999.com/ss%e5%85%8d%e8%b4%b9%e8%b4%a6%e5%8f%b7/",
    "https://gitlab.com/zhifan999/fq/-/wikis/v2ray%E5%85%8D%E8%B4%B9%E8%B4%A6%E5%8F%B7",
]

# 匹配常见代理协议链接的正则
NODE_PATTERN = re.compile(r'(?:vmess|vless|trojan|ss|ssr|hy2|hysteria2|tuic)://[^\s<>"\'`]+')

nodes = set()
headers = {'User-Agent': 'Mozilla/5.0'}

for url in URLS:
    try:
        req = urllib.request.Request(url, headers=headers)
        html = urllib.request.urlopen(req, timeout=15).read().decode('utf-8', errors='ignore')
        found = NODE_PATTERN.findall(html)
        for node in found:
            # 清理可能粘连的HTML转义字符
            clean_node = node.split('&amp;')[0].strip()
            nodes.add(clean_node)
    except Exception as e:
        print(f"抓取 {url} 失败: {e}")

if nodes:
    # 将所有节点换行拼接并进行 Base64 编码（小火箭标准订阅格式）
    raw_text = "\n".join(sorted(nodes))
    b64_sub = base64.b64encode(raw_text.encode('utf-8')).decode('utf-8')
    with open("sub.txt", "w", encoding="utf-8") as f:
        f.write(b64_sub)
    print(f"成功更新 {len(nodes)} 个节点。")
else:
    print("未提取到有效节点，保留原文件。")
