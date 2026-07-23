# 일본어 종합 학습 웹사이트

빌드 과정이나 외부 서버 없이 `index.html` 하나로 실행되는 정적 학습 사이트입니다.

## 실행

`index.html`을 직접 열거나 다음 명령으로 로컬 서버를 실행합니다.

```bash
python -m http.server 8000
```

브라우저에서 `http://localhost:8000`을 엽니다.

## 검사

```bash
python scripts/check_site.py
```

## 배포

폴더 전체를 GitHub Pages, Vercel 또는 다른 정적 호스팅에 업로드할 수 있습니다. PDF 연습장 링크를 유지하려면 `original_workbook.pdf`도 함께 배포해야 합니다.

학습 기록은 `kanaMemoryState`와 `japaneseExpansionState` localStorage 키에 저장되며 같은 브라우저에서만 유지됩니다.
