# 터미널 마크다운 뷰어 📖

터미널에서 마크다운 파일을 아름답게 렌더링하는 Python 프로그램입니다.

## 특징 ✨

- 🎨 **아름다운 렌더링**: Rich 라이브러리를 사용한 고품질 출력
- 🌈 **문법 강조**: 코드 블록의 문법을 자동으로 강조
- 🎭 **다양한 테마**: monokai, dracula, github-dark 등 여러 테마 지원
- 📏 **반응형**: 터미널 크기에 맞춰 자동 조정
- 🔧 **유연한 옵션**: 다양한 커스터마이징 옵션 제공
- 📥 **stdin 지원**: 파이프를 통한 입력 가능

## 설치 방법

### 자동 설치 (권장)

```bash
./install.sh
```

설치 스크립트가 자동으로:
- uv 설치 확인
- Python 패키지 설치
- 실행 권한 부여
- alias 설정

### 수동 설치

#### 1. uv 설치

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### 2. 필요한 패키지 설치

```bash
uv sync
```

#### 3. 실행 권한 부여 (선택사항)

```bash
chmod +x mdview.py
```

## 사용 방법

### 기본 사용법

```bash
# alias를 설정한 경우
mdview example.md

# 또는 uv run 사용
uv run python mdview.py example.md
```

### 다양한 옵션

#### 테마 변경
```bash
mdview --theme dracula example.md
mdview -t github-dark example.md
```

사용 가능한 테마:
- `monokai` (기본값)
- `dracula`
- `github-dark`
- `nord`
- `one-dark`
- `solarized-dark`
- `solarized-light`
- `material`

#### 출력 너비 조정
```bash
mdview --width 80 example.md
```

#### 패널 테두리 제거
```bash
mdview --no-panel example.md
```

#### 옵션 조합
```bash
mdview --theme dracula --width 100 --no-panel example.md
```

### stdin으로 입력받기

```bash
cat example.md | mdview

echo "# Hello World" | mdview

curl https://raw.githubusercontent.com/user/repo/main/README.md | mdview
```

### 도움말 보기

```bash
mdview --help
```

## 시스템 전역 설치 (선택사항)

프로그램을 어디서든 사용하려면 `install.sh` 스크립트를 실행하세요:

```bash
./install.sh
```

스크립트가 자동으로 alias를 설정해줍니다. 설정 후:

```bash
source ~/.zshrc  # 또는 source ~/.bashrc
```

### 수동 alias 설정

`~/.zshrc` 또는 `~/.bashrc`에 추가:

```bash
alias mdview='uv run --directory /path/to/markdown-viewer python3 /path/to/markdown-viewer/mdview.py'
```

## 예제

### 1. 간단한 문서 보기
```bash
mdview example.md
```

### 2. 다크 테마로 README 보기
```bash
mdview --theme dracula README.md
```

### 3. 좁은 너비로 출력
```bash
mdview --width 60 example.md
```

### 4. 웹에서 마크다운 가져와서 보기
```bash
curl -s https://raw.githubusercontent.com/python/cpython/main/README.rst | mdview
```

## 지원하는 마크다운 기능

- ✅ 제목 (H1-H6)
- ✅ 굵게, 기울임, 취소선
- ✅ 코드 블록 (문법 강조 포함)
- ✅ 인라인 코드
- ✅ 인용문
- ✅ 목록 (순서 있음/없음)
- ✅ 링크
- ✅ 표 (Table)
- ✅ 수평선
- ✅ 체크리스트
- ❌ 이미지 (터미널 제한)
- ❌ HTML (보안상 제한)

## 요구사항

- Python 3.8 이상
- uv (Python 패키지 관리자)
- rich >= 13.7.0
- click >= 8.1.7

## 향후 계획

- [ ] 파일 변경 감지 및 자동 새로고침
- [ ] 여러 파일 나란히 비교
- [ ] 설정 파일 지원
- [ ] 북마크 기능
- [ ] 검색 기능

## 라이선스

MIT License

## 기여

이슈나 풀 리퀘스트는 언제나 환영합니다!

---

**즐거운 마크다운 읽기 되세요!** 📚✨
