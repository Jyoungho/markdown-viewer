# 마크다운 뷰어 예제 📚

이것은 **터미널 마크다운 뷰어**의 예제 문서입니다.

## 주요 기능 ✨

1. **문법 강조**: 코드 블록을 예쁘게 표시합니다
2. **다양한 테마**: 여러 색상 테마를 지원합니다
3. **반응형**: 터미널 크기에 맞춰 자동 조정됩니다

## 코드 예제

### Python 코드

```python
def hello_world():
    """간단한 인사 함수"""
    print("안녕하세요, 세상!")
    
    for i in range(5):
        print(f"카운트: {i}")

if __name__ == "__main__":
    hello_world()
```

### JavaScript 코드

```javascript
const greet = (name) => {
  console.log(`안녕하세요, ${name}님!`);
};

// 배열 메서드 예제
const numbers = [1, 2, 3, 4, 5];
const doubled = numbers.map(n => n * 2);
console.log(doubled);
```

### Shell 명령어

```bash
# 마크다운 뷰어 설치
pip install -r requirements.txt

# 사용 예제
python mdview.py example.md

# 다른 테마로 보기
python mdview.py --theme dracula example.md
```

## 텍스트 스타일링

- **굵게**: 중요한 내용
- *기울임*: 강조하고 싶은 내용
- ~~취소선~~: 삭제된 내용
- `인라인 코드`: 짧은 코드 조각

## 인용문

> 프로그래밍은 단순히 컴퓨터에게 명령을 내리는 것이 아니라,
> 문제를 해결하는 창의적인 과정입니다.
> 
> — 누군가

## 표 (Table)

| 기능 | 설명 | 지원 여부 |
|------|------|-----------|
| 문법 강조 | 코드 블록 색상 표시 | ✅ |
| 테마 선택 | 다양한 색상 테마 | ✅ |
| 실시간 미리보기 | 파일 변경 감지 | 🚧 |
| 이미지 표시 | 터미널에서 이미지 | ❌ |

## 링크

- [GitHub](https://github.com)
- [Python 공식 문서](https://docs.python.org)
- [Rich 라이브러리](https://rich.readthedocs.io)

## 체크리스트

- [x] 기본 마크다운 렌더링
- [x] 코드 문법 강조
- [x] 커스텀 테마 지원
- [ ] 파일 감시 기능
- [ ] 이미지 지원

## 수학 수식 (제한적 지원)

인라인 수식: E = mc²

---

## 마무리

이 뷰어를 사용하면 터미널에서도 마크다운을 **아름답게** 볼 수 있습니다! 🎉

더 많은 정보는 README.md를 참고하세요.
