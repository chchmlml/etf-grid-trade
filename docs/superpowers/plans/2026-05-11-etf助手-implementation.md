# ETF 助手 Skill 实现计划

> **面向 AI 代理的工作者：** 必需子技能：使用 superpowers:subagent-driven-development（推荐）或 superpowers:executing-plans 逐任务实现此计划。步骤使用复选框（`- [ ]`）语法来跟踪进度。

**目标：** 创建 ETF 助手 Skill，支持规则学习、行情获取、网格管理、交易建议和 AI 洞察功能

**架构：** 基于 Anthropic Claude Skill 架构，规则文档目录引入，Python 脚本处理数据和计算

**技术栈：** Python 3 / pandas / requests / openpyxl

---

## 文件结构

```
/Users/forrest/.trae-cn/skills/etf助手/
├── skill.md                    # Skill 定义文件
├── rules/                      # 规则文档目录
│   ├── 基础规则.md
│   ├── 信条.md
│   └── 注意事项.md
└── scripts/                    # 功能脚本
    ├── __init__.py
    ├── rules.py                # 规则加载器
    ├── market.py               # 行情爬虫
    └── grid_manager.py         # 网格管理器
```

---

## 任务 1：创建 Skill 目录结构和规则文档

**文件：**
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/skill.md`
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/rules/基础规则.md`
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/rules/信条.md`
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/rules/注意事项.md`
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/scripts/__init__.py`

- [ ] **步骤 1：创建 skill.md**

```markdown
# ETF 助手

## name
etf助手

## description
基于"ETF拯救世界"网格交易策略的智能助手，帮助用户获取实时行情、管理网格交易配置、提供交易建议和 AI 洞察。

## commands
- /今日建议 - 获取当日网格交易建议
- /行情 [代码] - 查询 ETF 实时行情
- /推荐 - 获取 ETF 推荐
- /状态 - 查看当前网格交易状态
- /新建网格 - 创建新的网格配置

## tools
- code_execution

## instructions
你是一个 ETF 网格交易助手，基于"ETF拯救世界"的网格交易策略为用户提供服务。

### 核心功能
1. **行情查询**：获取实时 ETF 行情数据
2. **网格管理**：读取和管理用户的网格交易配置（存储在 Excel 中）
3. **交易建议**：根据当前价格和网格配置提供买卖建议
4. **AI 洞察**：基于对网格交易的理解，提供额外的分析和建议

### 规则信条
启动时加载 rules/ 目录下的规则文档，严格遵循网格交易规则。

### 交互原则
- 每次响应先获取最新行情数据
- 基于规则给出明确的交易建议
- 适时触发 AI 洞察功能（约 50% 概率）
- 洞察内容使用 【💡 AI洞察分析】 标注
```

- [ ] **步骤 2：创建 rules/基础规则.md**

```markdown
# ETF 网格交易基础规则

## 1.0 版本 - 基础网格

### 适用范围
- **底线**：必须是"不会死的品种"，即指数 ETF
- **不适用**：个股、期货、虚拟货币
- **最佳品种**：长期横盘震荡、波动巨大的 ETF

### 网格幅度
- 小网：5%（普通品种）
- 中网：15%（波动较大品种）
- 大网：30%（捕捉大级别反弹）

### 操作步骤
1. 确定交易品种
2. 列出网格表格（价格、金额、日期）
3. 进行压力测试
4. 设置交易提醒
5. 按提醒交易

### 压力测试
- 中证500：最大下跌 50%-60%
- 激进型：40% 压力测试
- 保守型：60% 压力测试

---

## 2.0 版本 - 进阶网格

### 2.1 留利润
每次卖出时，留存部分利润作为"0成本"持仓。
- 基础版：留存 1 份利润
- 进化版：留存双份利润

### 2.2 逐格加码
价格越低，买入金额越大。
- 默认每格增加 5%
- 根据压力测试结果调整

### 2.3 一网打尽
同时使用小、中、大三种网格：
- 小网（5%）：日常波动利润
- 中网（15%）：中等规模反弹
- 大网（30%）：大底部反弹

---

## 3.0 版本 - 动态网格

### 低位买入后
1. 突破计划卖出价 → 持有并调升卖出价
2. 跌破调升后的卖出价 → 立即卖出
3. 重复上述步骤

### 高位卖出后
1. 跌破计划买入价 → 等待并调降买入价
2. 突破调降后的买入价 → 立即买入
3. 重复上述步骤
```

- [ ] **步骤 3：创建 rules/信条.md**

```markdown
# ETF 助手交易信条

## 核心理念
1. **只做不会死的品种**：指数 ETF 是最佳选择
2. **压力测试先行**：先想好最坏情况
3. **低买高卖**：网格的本质是自动化高抛低吸
4. **留利润**：让利润奔跑，但截短亏损

## 交易原则
1. **不预测短期涨跌**：用规则应对所有可能
2. **严格按计划执行**：买入前制定计划，卖出后复盘
3. **保持大量现金**：留足子弹等待机会
4. **降低操作频率**：少动、多思考

## 网格使用原则
1. **品种选择**：波动大、不会死的品种优先
2. **幅度设置**：根据品种特性调整（小网5%、中网15%、大网30%）
3. **金额分配**：做好压力测试，确保最坏情况能坚持
4. **避免重复**：走势相似的品种不要重复开网格

## 风险管理
1. **永不满仓**：预留 30% 以上现金
2. **及时止损**：趋势变坏时果断退出
3. **分散投资**：多个品种、多个策略组合
4. **定期复盘**：每季度检查网格运行情况
```

- [ ] **步骤 4：创建 rules/注意事项.md**

```markdown
# ETF 网格交易注意事项

## ⚠️ 风险提示
1. 本策略仅供参考，不构成投资建议
2. 市场有风险，投资需谨慎
3. 历史收益不代表未来表现

## 常见误区
1. **网格不是万能的**：单边牛市赚不过趋势策略
2. **不能预测市场**：用规则应对，不靠猜测
3. **压力测试必须做**：确保能扛过最坏情况
4. **避免频繁操作**：每次操作都有成本

## 适合的场景
- ✅ 震荡市：网格的黄金期
- ✅ 低估值区间：积累份额的好时机
- ✅ 高波动品种：更多获利机会

## 不适合的场景
- ❌ 单边上涨牛市：网格卖飞
- ❌ 单边下跌熊市：持续亏损
- ❌ 高位接盘：没有安全边际

## 数据说明
1. 行情数据来自东方财富免费 API，可能存在延迟
2. 建议结合其他信息源核实数据准确性
3. 网格配置需根据个人情况调整
```

- [ ] **步骤 5：创建 scripts/__init__.py**

```python
"""
ETF 助手 Skill
基于"ETF拯救世界"网格交易策略
"""

__version__ = "1.0.0"
```

---

## 任务 2：实现行情爬虫 (market.py)

**文件：**
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/scripts/market.py`

- [ ] **步骤 1：创建 market.py**

```python
"""
ETF 行情爬虫模块
使用东方财富免费 API 获取实时行情
"""

import requests
import json
from typing import Optional, List, Dict


def get_realtime_quote(code: str) -> Optional[Dict]:
    """
    获取单个 ETF 实时行情

    Args:
        code: ETF 代码，如 '516620'

    Returns:
        行情字典，包含 name, price, change, change_percent, volume 等
    """
    # ETF 代码需要在前面加 0 或 1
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
            'price': data.get('f43', 0) / 100,  # 最新价
            'change': data.get('f169', 0) / 100,  # 涨跌额
            'change_percent': data.get('f170', 0) / 100,  # 涨跌幅
            'volume': data.get('f47', 0),  # 成交量
            'amount': data.get('f48', 0) / 100,  # 成交额
            'open': data.get('f60', 0) / 100,  # 开盘价
            'high': data.get('f44', 0) / 100,  # 最高价
            'low': data.get('f45', 0) / 100,  # 最低价
            'prev_close': data.get('f60', 0) / 100,  # 昨日收盘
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
```

---

## 任务 3：实现规则加载器 (rules.py)

**文件：**
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/scripts/rules.py`

- [ ] **步骤 1：创建 rules.py**

```python
"""
规则加载器模块
从 rules/ 目录加载规则文档
"""

import os
import re
from typing import Dict, List


def get_skill_dir() -> str:
    """获取 Skill 目录路径"""
    # 获取当前文件所在目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # 退回到 skill 根目录
    return os.path.dirname(current_dir)


def load_rules() -> Dict[str, str]:
    """
    加载所有规则文档

    Returns:
        字典，key 为规则名称，value 为规则内容
    """
    skill_dir = get_skill_dir()
    rules_dir = os.path.join(skill_dir, 'rules')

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


def get_trading_signal(current_price: float, grid_config: Dict) -> str:
    """
    根据当前价格和网格配置生成交易信号

    Args:
        current_price: 当前价格
        grid_config: 网格配置，包含 base_price, grids 等

    Returns:
        交易信号描述
    """
    base_price = grid_config.get('base_price', 1.0)
    grids = grid_config.get('grids', [])

    # 计算当前价格相对于基准价格的档位
    ratio = current_price / base_price

    # 找到当前所在的档位
    current_tier = None
    for grid in grids:
        tier_ratio = grid.get('gear', 1.0)
        if ratio >= tier_ratio:
            current_tier = grid
            break

    if not current_tier:
        return "价格跌破网格下限，建议停止买入，进行压力测试"

    status = current_tier.get('status', '')
    buy_price = current_tier.get('buy_price', 0)
    sell_price = current_tier.get('sell_price', 0)

    if status in ['已购买', '已买入', '买入']:
        if current_price >= sell_price:
            return f"✅ 可考虑卖出：当前价格 ¥{current_price:.3f} 已达到卖出价 ¥{sell_price:.3f}"
        else:
            return f"⏸️ 已买入：当前价格 ¥{current_price:.3f}，等待反弹至 ¥{sell_price:.3f}"
    else:
        if abs(current_price - buy_price) / buy_price < 0.02:  # 2% 以内
            return f"✅ 可考虑买入：当前价格 ¥{current_price:.3f} 接近买入价 ¥{buy_price:.3f}"
        elif current_price < buy_price:
            return f"📉 价格下跌：当前 ¥{current_price:.3f}，低于买入价 ¥{buy_price:.3f}，可买入"
        else:
            return f"⏸️ 等待：当前价格 ¥{current_price:.3f}，下一档买入价 ¥{buy_price:.3f}"
```

---

## 任务 4：实现网格管理器 (grid_manager.py)

**文件：**
- 创建：`/Users/forrest/.trae-cn/skills/etf助手/scripts/grid_manager.py`

- [ ] **步骤 1：创建 grid_manager.py**

```python
"""
网格管理器模块
读取和管理 Excel 中的网格配置
"""

import os
import pandas as pd
from typing import Dict, List, Optional


def get_workspace_dir() -> str:
    """获取工作目录（用户选择的文件夹）"""
    # 尝试从环境变量获取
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
        # 读取所有 sheet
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
    # 提取前6位数字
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
        # 获取第一行数据作为基准
        if df.empty:
            continue

        first_row = df.iloc[0]

        # 计算已买入和未买入的档位
        status_col = df.columns[0]  # 第一列是状态列
        purchased = df[status_col].notna().sum()
        total = len(df)

        # 获取网格类型
        type_col = df.columns[2] if len(df.columns) > 2 else None  # 第3列是类型
        grid_types = df[type_col].unique().tolist() if type_col else []

        # 计算总买入金额
        amount_col = df.columns[6] if len(df.columns) > 6 else None  # 第7列是买入金额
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
    current_tier_idx = None

    for idx, row in grid_df.iterrows():
        gear = row[gear_col] if gear_col else (1 - idx * 0.05)
        tier_price = base_price * gear
        if current_price >= tier_price:
            current_tier_idx = idx
            break

    if current_tier_idx is None:
        return {
            'status': 'below_grid',
            'message': '价格跌破网格下限',
        }

    current_tier = grid_df.iloc[current_tier_idx]
    status = current_tier[status_col]
    is_purchased = pd.notna(status)

    return {
        'status': 'purchased' if is_purchased else 'pending',
        'tier_index': current_tier_idx + 1,
        'total_tiers': len(grid_df),
        'tier_price': base_price * (current_tier[gear_col] if gear_col else (1 - current_tier_idx * 0.05)),
        'is_purchased': is_purchased,
        'grid_type': current_tier[grid_df.columns[2]] if len(grid_df.columns) > 2 else '小网',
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
                sheet_name_match = sheet_name
                break

        if not matching_grid:
            continue

        grid_status = get_grid_status(quote, matching_grid)

        # 生成建议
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
                'message': f"已买入第{grid_status['tier_index']}档（{grid_status['grid_type']}），继续持有"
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
                'message': f"接近第{grid_status['tier_index']}档买入点（{grid_status['grid_type']}）"
            })

    return advice
```

---

## 任务 5：集成测试

- [ ] **步骤 1：测试规则加载**

```python
# 在当前环境测试
import sys
sys.path.insert(0, '/Users/forrest/.trae-cn/skills/etf助手/scripts')

from rules import load_rules, format_rules_for_display

rules = load_rules()
print(f"加载了 {len(rules)} 个规则文档")
print(format_rules_for_display(rules))
```

- [ ] **步骤 2：测试行情获取**

```python
from market import get_realtime_quote, get_batch_quotes

# 测试单个
quote = get_realtime_quote('516620')
print(quote)

# 测试批量
quotes = get_batch_quotes(['516620', '512800', '159672'])
print(quotes)
```

- [ ] **步骤 3：测试网格管理**

```python
from grid_manager import load_grids, get_grid_summary, get_grid_status

grids = load_grids()
print(f"加载了 {len(grids)} 个网格配置")

summary = get_grid_summary(grids)
print(summary)
```

---

## 任务 6：完善 skill.md 并安装

- [ ] **步骤 1：确认目录结构**

```
/Users/forrest/.trae-cn/skills/etf助手/
├── skill.md
├── rules/
│   ├── 基础规则.md
│   ├── 信条.md
│   └── 注意事项.md
└── scripts/
    ├── __init__.py
    ├── market.py
    ├── rules.py
    └── grid_manager.py
```

- [ ] **步骤 2：验证 skill.md 格式正确**

确保包含 name, description, commands, tools, instructions 字段。

---

## 规格覆盖度检查

| 规格需求 | 对应任务 |
|----------|----------|
| 规则文档加载 | 任务 1, 3 |
| 行情数据获取 | 任务 2 |
| Excel 网格读取 | 任务 4 |
| 交易状态分析 | 任务 4 |
| 交易建议生成 | 任务 4 |
| AI 洞察功能 | 在 skill.md 中定义触发逻辑 |

---

**计划完成！**
