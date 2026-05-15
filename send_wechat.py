import requests
import os
import sys

def send(content):
    url = os.environ.get('WECHAT_WEBHOOK_URL')
    if not url:
        print("Error: 环境变量 WECHAT_WEBHOOK_URL 未设置")
        sys.exit(1)

    payload = {
        "msgtype": "markdown",
        "markdown": {"content": content}
    }
    r = requests.post(url, json=payload, timeout=10)
    print(f"企业微信推送结果: {r.status_code} {r.text}")

if __name__ == "__main__":
    if not os.path.exists('analysis.txt'):
        print("Error: analysis.txt 不存在，跳过推送")
        sys.exit(0)
    with open('analysis.txt', encoding='utf-8') as f:
        content = f.read().strip()
    if content:
        send(content)
    else:
        print("analysis.txt 内容为空，跳过推送")
