# 기사 인터뷰 문장 디스플레이

엑셀의 각 행을 한 화면씩 보여주는 Streamlit 앱입니다. D열의 기사 내용을 화면 중앙에 표시하고, 바로 아래에 날짜와 매체명을 함께 출력합니다. 기본 설정은 30초마다 무작위 순서로 다음 문장으로 이동합니다. 한 바퀴 동안 모든 기사를 한 번씩 보여준 뒤 순서를 다시 섞습니다.

## 실행

```bash
pip install -r requirements.txt
streamlit run main.py
```

## GitHub 및 Streamlit Community Cloud 배포

1. `main.py`, `requirements.txt`, `interview.xlsx`를 GitHub 저장소 루트에 올립니다.
2. Streamlit Community Cloud에서 저장소를 연결하고 앱 파일로 `main.py`를 지정합니다.
3. 전시 화면에서는 브라우저를 전체 화면으로 전환하면 됩니다.

## 엑셀 열 구조

현재 파일 기준으로 A열은 날짜, B열은 시각(표시하지 않음), C열은 매체명, D열은 기사 내용입니다. 데이터가 바뀌어도 이 열 순서를 유지하면 됩니다. 헤더 행 없이 첫 행부터 데이터로 읽습니다.


## Amazon 태블릿에서 보기

태블릿 가로 방향 사용을 권장합니다. 기사 글자는 문장 길이와 무관하게 36px로 고정되며, 긴 문장은 같은 글자 크기로 줄바꿈됩니다.
