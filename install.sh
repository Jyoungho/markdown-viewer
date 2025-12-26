#!/bin/bash
# 마크다운 뷰어 설치 스크립트

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SHELL_CONFIG=""

# 사용 중인 셸 감지 (사용자의 기본 셸 확인)
USER_SHELL=$(basename "$SHELL")

if [ "$USER_SHELL" = "zsh" ]; then
    SHELL_CONFIG="$HOME/.zshrc"
elif [ "$USER_SHELL" = "bash" ]; then
    SHELL_CONFIG="$HOME/.bashrc"
else
    echo "지원하지 않는 셸입니다. zsh 또는 bash를 사용해주세요."
    echo "현재 셸: $USER_SHELL"
    exit 1
fi

echo "🔧 마크다운 뷰어 설치 중..."
echo ""

# 1. uv 설치 확인
if ! command -v uv &> /dev/null; then
    echo "❌ uv가 설치되어 있지 않습니다."
    echo "다음 명령어로 uv를 설치해주세요:"
    echo "  curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi

# 2. Python 패키지 설치
echo "📦 Python 패키지 설치 중 (uv 사용)..."
cd "$SCRIPT_DIR"
uv sync > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "✅ 패키지 설치 완료"
else
    echo "❌ 패키지 설치 실패"
    exit 1
fi

# 3. 실행 권한 부여
echo "🔐 실행 권한 부여 중..."
chmod +x "$SCRIPT_DIR/mdview.py"
echo "✅ 실행 권한 부여 완료"

# 4. alias 추가
echo ""
echo "🔗 alias 설정 중..."
ALIAS_LINE="alias mdview='uv run --directory $SCRIPT_DIR python3 $SCRIPT_DIR/mdview.py'"

# 이미 alias가 있는지 확인
if grep -q "alias mdview=" "$SHELL_CONFIG" 2>/dev/null; then
    echo "⚠️  mdview alias가 이미 존재합니다."
    echo "   $SHELL_CONFIG 파일을 확인해주세요."
else
    echo "" >> "$SHELL_CONFIG"
    echo "# Markdown Viewer" >> "$SHELL_CONFIG"
    echo "$ALIAS_LINE" >> "$SHELL_CONFIG"
    echo "✅ alias 추가 완료: $SHELL_CONFIG"
fi

echo ""
echo "🎉 설치 완료!"
echo ""
echo "다음 명령어를 실행하여 alias를 활성화하세요:"
echo "  source $SHELL_CONFIG"
echo ""
echo "또는 새 터미널을 열면 자동으로 적용됩니다."
echo ""
echo "사용 예시:"
echo "  mdview example.md"
echo "  mdview --theme dracula README.md"
echo "  cat file.md | mdview"
