"""
ETF 行情爬虫模块
使用东方财富免费 API 获取实时行情
"""

import requests
from typing import Optional, List, Dict


def get_realtime_quote(code: str) -> Optional[Dict]:
    """
    获取单个 ETF 实时行情

    Args:
        code: ETF 代码，如 '516620'

    Returns:
        行情字典，包含 name, price, change, change_percent 等
    """
    # ETF 代码映射到 secid
    if code.startswith('5') or code.startswith('15'):
        secid = f'1.{code}'
    else:
        secid = f'0.{code}'

    url = 'https://push2.eastmoney.com/api/qt/stock/get'
    params = {
        'secid': secid,
        'fields': 'f43,f57,f58,f107,f50,f169,f170,f171,f47,f48,f60'
    }

    try:
        resp = requests.get(url, params=params, timeout=10)
        data = resp.json().get('data', {})

        if not data:
            return None

        return {
            'code': code,
            'name': data.get('f58', ''),
            'price': data.get('f43', 0) / 100,
            'change': data.get('f169', 0) / 100,
            'change_percent': data.get('f170', 0) / 100,
            'volume': data.get('f47', 0),
            'amount': data.get('f48', 0) / 100,
            'open': data.get('f60', 0) / 100,
            'high': data.get('f44', 0) / 100,
            'low': data.get('f45', 0) / 100,
            'prev_close': data.get('f60', 0) / 100,
        }
    except Exception as e:
        print(f"获取行情失败 {code}: {e}")
        return None


def get_batch_quotes(codes: List[str]) -> List[Dict]:
    """
    批量获取 ETF 行情

    Args:
        codes: ETF 代码列表

    Returns:
        行情字典列表
    """
    if not codes:
        return []

    # 构建 secids
    secids = []
    for code in codes:
        if code.startswith('5') or code.startswith('15'):
            secids.append(f'1.{code}')
        else:
            secids.append(f'0.{code}')

    url = 'https://push2.eastmoney.com/api/qt/ulist.np/get'
    params = {
        'fltt': 2,
        'invt': 2,
        'secids': ','.join(secids),
        'fields': 'f2,f3,f4,f5,f6,f7,f12,f14,f15,f16,f17,f18'
    }

    try:
        resp = requests.get(url, params=params, timeout=15)
        data = resp.json().get('data', {}).get('diff', [])

        results = []
        for item in data:
            results.append({
                'code': item.get('f12', ''),
                'name': item.get('f14', ''),
                'price': item.get('f2', 0),
                'change': item.get('f3', 0),
                'change_percent': item.get('f4', 0),
                'volume': item.get('f5', 0),
                'amount': item.get('f6', 0),
                'open': item.get('f15', 0),
                'high': item.get('f16', 0),
                'low': item.get('f17', 0),
            })

        return results
    except Exception as e:
        print(f"批量获取行情失败: {e}")
        return []
