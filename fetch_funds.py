import requests
import json
import yaml
import datetime
import sys

def fetch_fund_nav(code):
    """从天天基金抓取基金估算净值"""
    url = f"https://fundgz.1234567.com.cn/js/{code}.js"
    headers = {'Referer': 'https://fund.eastmoney.com/'}
    try:
        r = requests.get(url, headers=headers, timeout=10)
        s = r.text
        data = json.loads(s[s.index('(') + 1:s.rindex(')')])
        return data
    except Exception as e:
        return {"fundcode": code, "error": str(e)}

def fetch_indices():
    """抓取主要A股指数"""
    ids = {
        "上证指数": "1.000001",
        "沪深300": "1.000300",
        "创业板指": "0.399006",
        "深证成指": "0.399001",
    }
    out = {}
    for name, sid in ids.items():
        try:
            url = f"https://push2.eastmoney.com/api/qt/stock/get?secid={sid}&fields=f43,f170"
            r = requests.get(url, timeout=10)
            d = r.json()['data']
            out[name] = {
                "price": round(d['f43'] / 100, 2),
                "chg_pct": round(d['f170'] / 100, 2)
            }
        except Exception as e:
            out[name] = {"error": str(e)}
    return out

def main():
    with open('config.yaml', encoding='utf-8') as f:
        cfg = yaml.safe_load(f)

    funds = []
    for item in cfg['funds']:
        d = fetch_fund_nav(item['code'])
        d['shares'] = item['shares']
        d['alias'] = item.get('alias', d.get('name', item['code']))
        funds.append(d)

    result = {
        "date": datetime.date.today().isoformat(),
        "market": fetch_indices(),
        "funds": funds
    }

    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
