"""
网格管理器模块
读取和管理 Excel 中的网格配置
"""

import os
import pandas as pd
from typing import Dict, List, Optional


def get_workspace_dir() -> str:
    """获取工作目录"""
    workspace = os.environ.get('WORKSPACE', '/sessions/6a013f9f135ac5304908fe89/workspace')
    return workspace


def load_grids(excel_path: Optional[str] = None) -> Dict[str, pd.DataFrame]:
    """
    加载网格配置 Excel

    Args:
        excel_path: Excel 文件路径，默认使用 workspace 中的网格交易.xlsx

    Returns:
        字典，key 为 sheet 名称，value 为 DataFrame
    """
    if excel_path is None:
        workspace = get_workspace_dir()
        excel_path = os.path.join(workspace, '网格交易.xlsx')

    if not os.path.exists(excel_path):
        return {}

    try:
        xlsx = pd.ExcelFile(excel_path)
        grids = {}

        for sheet_name in xlsx.sheet_names:
            df = pd.read_excel(xlsx, sheet_name=sheet_name)
            grids[sheet_name] = df

        return grids
    except Exception as e:
        print(f"加载网格配置失败: {e}")
        return {}


def extract_etf_code(sheet_name: str) -> str:
    """
    从 sheet 名称中提取 ETF 代码

    Args:
        sheet_name: sheet 名称，格式如 "516620 影视ETF"

    Returns:
        ETF 代码
    """
    match = ''.join(filter(str.isdigit, sheet_name))
    return match[:6] if match else sheet_name


def get_grid_summary(grids: Dict[str, pd.DataFrame]) -> List[Dict]:
    """
    获取所有网格的摘要信息

    Args:
        grids: 网格配置字典

    Returns:
        摘要信息列表
    """
    summary = []

    for sheet_name, df in grids.items():
        if df.empty:
            continue

        # 计算已买入和未买入的档位
        status_col = df.columns[0]
        purchased = df[status_col].notna().sum()
        total = len(df)

        # 获取网格类型
        type_col = df.columns[2] if len(df.columns) > 2 else None
        grid_types = df[type_col].unique().tolist() if type_col else []

        # 计算总买入金额
        amount_col = df.columns[6] if len(df.columns) > 6 else None
        total_amount = df[amount_col].sum() if amount_col else 0

        summary.append({
            'sheet_name': sheet_name,
            'code': extract_etf_code(sheet_name),
            'purchased': purchased,
            'total': total,
            'grid_types': grid_types,
            'total_amount': total_amount,
        })

    return summary


def get_grid_status(quote: Dict, grid_df: pd.DataFrame) -> Dict:
    """
    根据行情获取网格状态

    Args:
        quote: 行情字典
        grid_df: 网格 DataFrame

    Returns:
        状态字典
    """
    current_price = quote.get('price', 0)
    if not current_price or current_price == 0:
        return {'error': '行情数据无效'}

    # 获取基准价格（第一行的买入价格）
    buy_price_col = None
    for col in grid_df.columns:
        if '买入价格' in str(col):
            buy_price_col = col
            break

    if buy_price_col is None:
        return {'error': '网格配置格式错误'}

    base_price = grid_df.iloc[0][buy_price_col]

    # 找到当前所在的档位
    status_col = grid_df.columns[0]
    gear_col = grid_df.columns[3] if len(grid_df.columns) > 3 else None

    for idx in range(len(grid_df) - 1, -1, -1):
        row = grid_df.iloc[idx]
        gear_value = row[gear_col] if gear_col else (1 - idx * 0.05)
        # 确保 gear 是数值类型
        if isinstance(gear_value, str):
            try:
                gear = float(gear_value)
            except:
                gear = 1 - idx * 0.05
        else:
            gear = float(gear_value) if gear_value else (1 - idx * 0.05)
        tier_price = base_price * gear
        if current_price >= tier_price:
            status = row[status_col]
            is_purchased = pd.notna(status)

            return {
                'status': 'purchased' if is_purchased else 'pending',
                'tier_index': idx + 1,
                'total_tiers': len(grid_df),
                'tier_price': tier_price,
                'is_purchased': is_purchased,
                'grid_type': row[grid_df.columns[2]] if len(grid_df.columns) > 2 else '小网',
            }

    return {
        'status': 'below_grid',
        'message': '价格跌破网格下限',
    }


def generate_trading_advice(quotes: List[Dict], grids: Dict[str, pd.DataFrame]) -> List[Dict]:
    """
    生成交易建议

    Args:
        quotes: 行情列表
        grids: 网格配置字典

    Returns:
        建议列表
    """
    advice = []

    for quote in quotes:
        code = quote.get('code', '')
        price = quote.get('price', 0)

        # 找到对应的网格
        matching_grid = None
        for sheet_name in grids.keys():
            if code in sheet_name or code == extract_etf_code(sheet_name):
                matching_grid = grids[sheet_name]
                break

        if matching_grid is None:
            continue

        grid_status = get_grid_status(quote, matching_grid)

        if grid_status.get('error'):
            continue

        if grid_status['is_purchased']:
            advice.append({
                'code': code,
                'name': quote.get('name', ''),
                'price': price,
                'change_percent': quote.get('change_percent', 0),
                'action': '持有',
                'tier': grid_status['tier_index'],
                'grid_type': grid_status['grid_type'],
                'message': f"已买入第{grid_status['tier_index']}档（{grid_status['grid_type']}），继续持有",
            })
        else:
            advice.append({
                'code': code,
                'name': quote.get('name', ''),
                'price': price,
                'change_percent': quote.get('change_percent', 0),
                'action': '可买入',
                'tier': grid_status['tier_index'],
                'grid_type': grid_status['grid_type'],
                'message': f"接近第{grid_status['tier_index']}档买入点（{grid_status['grid_type']}）",
            })

    return advice
