# Blog Auto Poster

간단한 Python 스크립트로 티스토리와 네이버 블로그에 글을 자동으로 올릴 수 있습니다.

## 준비 사항

1. Python 3.9+ 설치
2. 의존성 설치
   ```bash
   pip install -r requirements.txt
   ```
3. `.env` 파일 생성
   ```bash
   copy .env.example .env
   ```
4. `.env` 에 실제 토큰/블로그 정보 입력

## 실행 예시

```bash
python auto_poster.py --title "테스트 제목" --content "테스트 본문입니다." --target both
```

## 참고

- 티스토리는 `TISTORY_ACCESS_TOKEN`, `TISTORY_BLOG_NAME` 필요
- 네이버 블로그는 `NAVER_ACCESS_TOKEN` 필요
- 실제 서비스에 따라 API 권한/스코프 설정이 필요합니다.
