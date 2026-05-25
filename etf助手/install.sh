#!/bin/bash
# ETF 助手 Skill 安装脚本

SKILL_NAME="etf助手"
TARGET_DIR="$HOME/.trae-cn/skills/$SKILL_NAME"

# 检测平台并安装
if [ -d "$HOME/.trae-cn/skills" ]; then
    echo "检测到 Trae 平台..."
    mkdir -p "$HOME/.trae-cn/skills"
    cp -r "$(dirname "$0")" "$TARGET_DIR"
    echo "✅ 已安装到: $TARGET_DIR"
elif [ -d "$HOME/.claude/skills" ]; then
    echo "检测到 Claude Code 平台..."
    mkdir -p "$HOME/.claude/skills"
    cp -r "$(dirname "$0")" "$HOME/.claude/skills/$SKILL_NAME"
    echo "✅ 已安装到: $HOME/.claude/skills/$SKILL_NAME"
elif [ -d "$HOME/.cursor" ]; then
    echo "检测到 Cursor 平台..."
    mkdir -p "$HOME/.cursor/rules"
    cp -r "$(dirname "$0")" "$HOME/.cursor/rules/$SKILL_NAME"
    echo "✅ 已安装到: $HOME/.cursor/rules/$SKILL_NAME"
else
    echo "⚠️ 未检测到支持的平台"
    echo "手动安装：将 $(dirname "$0") 复制到以下目录之一："
    echo "  - ~/.trae-cn/skills/"
    echo "  - ~/.claude/skills/"
    echo "  - ~/.cursor/rules/"
fi

echo ""
echo "安装完成！在对话中输入 /etf-helper 即可使用"
