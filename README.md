# asdfsunwow.github.io

- [포트폴리오](https://asdfsunwow.github.io/) `index.html`
- [스프링랩스 서비스 소개](https://asdfsunwow.github.io/springlabs.html) `springlabs.html` (인쇄하면 A4 한 장)

`index.html`과 `springlabs.html`은 빌드 결과물입니다. 문구나 디자인은 `src/*.src.html`에서 고친 뒤 다시 빌드합니다.
쓰인 글자만 추려 글꼴을 넣기 때문에, 완성본을 직접 고치면 새 글자가 다른 글꼴로 보일 수 있습니다.

    uv run --no-project --with fonttools --with brotli python src/build.py

글꼴: Pretendard, Noto Serif CJK KR (SIL Open Font License 1.1)
