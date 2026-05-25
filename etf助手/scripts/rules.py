"""
规则加载器模块
从 references/ 目录加载规则文档
"""

import os
from typing import Dict


def get_skill_dir() -> str:
    """获取 Skill 目录路径"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(current_dir)


def load_rules() -> Dict[str, str]:
    """
    加载所有规则文档

    Returns:
        字典，key 为规则名称，value 为规则内容
    """
    skill_dir = get_skill_dir()
    rules_dir = os.path.join(skill_dir, 'references')

    rules = {}
    rule_files = ['基础规则.md', '信条.md', '注意事项.md']

    for filename in rule_files:
        filepath = os.path.join(rules_dir, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                name = filename.replace('.md', '')
                rules[name] = f.read()

    return rules


def format_rules_for_display(rules: Dict[str, str]) -> str:
    """
    格式化规则为可读文本

    Args:
        rules: 规则字典

    Returns:
        格式化后的文本
    """
    output = []
    output.append("=" * 50)
    output.append("ETF 助手规则信条")
    output.append("=" * 50)
    output.append("")

    for name, content in rules.items():
        output.append(f"【{name}】")
        output.append(content)
        output.append("")

    return "\n".join(output)


def get_trading_signal(current_price: float, base_price: float, tier_info: Dict) -> str:
    """
    根据当前价格生成交易信号

    Args:
        current_price: 当前价格
        base_price: 基准价格
        tier_info: 档位信息

    Returns:
        交易信号描述
    """
    ratio = current_price / base_price

    if tier_info.get('is_purchased'):
        return f"⏸️ 已买入第{tier_info.get('tier', 1)}档，等待反弹至卖出价"
    else:
        if abs(current_price - tier_info.get('tier_price', base_price)) / tier_info.get('tier_price', base_price) < 0.02:
            return f"✅ 可考虑买入：当前价格 ¥{current_price:.3f} 接近买入价"
        elif current_price < tier_info.get('tier_price', base_price):
            return f"📉 价格下跌：当前 ¥{current_price:.3f}，低于买入价，可买入"
        else:
            return f"⏸️ 等待：当前价格 ¥{current_price:.3f}，下一档买入价 ¥{tier_info.get('tier_price', base_price):.3f}"
