# Gauss Quadrature Lab

**가우스 구적법 교육 및 실습 | Engineering Academy**

김시조 (Prof. See Jo Kim) · 국립경국대학교 명예교수

## 소개

1D, 2D, 3D Gauss–Legendre 구적법의 수학적 원리와 Python 및 JavaScript 실습 자료를 단계적으로 제공한다. 수치해석과 유한요소법(FEM)을 학습하는 학생을 대상으로 한다.

## 온라인 실습

GitHub Pages 활성화 후: https://seejokim1.github.io/Gauss_Quadrature_Lab/

| 차원 | 주제 | 상태 |
|---|---|---|
| 1D | 함수의 정적분 | 준비 중 |
| 2D | 사각형 면적 계산 | 준비 중 |
| 3D | [8절점 육면체 부피 계산](3D/gauss_hexahedron_learning_v2.html) | 제공 |

3D 강의에는 형상함수, 좌표변환, 자코비안, 1·8·27점 구적법 실습, 객관식 10문제와 주관식 10문제가 포함된다. 절두각뿔 예제의 해석적 부피는 28이며 1점 결과는 27, 8점 결과는 28이다.

## 실행 방법

HTML은 다운로드 후 브라우저에서 열거나 GitHub Pages로 접속한다. YouTube 강의에는 인터넷 연결이 필요하다.

Python 실습은 저장소 루트에서 다음 명령을 실행한다.

```bash
python -m pip install -r requirements.txt
python 3D/gauss_hexahedron.py
```

## GitHub Pages 설정

Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save.

## 자료 추가 방법

1. 해당 차원 폴더(1D, 2D, 3D)에 HTML 및 Python 파일을 추가한다.
2. 루트 index.html에 새 강의 링크를 등록한다.
3. README.md의 강의 목록과 상태를 갱신한다.
4. Commit changes로 변경 사항을 저장한다.

## 관련 자료

- [육면체 부피 강의 영상](https://www.youtube.com/watch?v=O9blTJZcyd4)
- [YouTube – See Jo Kim](https://www.youtube.com/@SeeJo-Kim)
- [수치해석 강의 홈페이지](https://seejokim.org/numerical-analysis/)
- [Python 수치해석 저장소](https://github.com/seejokim1/NA_with_python)

교재: 파이썬을 이용한 알기쉬운 수치해석 – 김시조

## 이용 안내

교육용 자료이며 별도의 공개 라이선스는 아직 지정하지 않았다.
