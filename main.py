
import streamlit as st
import pandas as pd

# 페이지 설정
st.set_page_config(
    page_title="청소년 스마트폰 중독과 학업 집중도",
    page_icon="📱",
    layout="wide"
)

# 제목
st.title("📱 스마트폰 중독은 정말 학업 집중도를 낮추는가?")
st.write("청소년의 스마트폰 과의존과 학업 집중도의 관계 분석")

st.divider()

# 데이터 직접 입력 (CSV 파일 필요 없음)
rate_data = pd.DataFrame({
    "연도": [2021, 2022, 2023, 2024, 2025],
    "과의존 위험군 비율": [37.0, 40.1, 40.1, 42.6, 43.0]
})

score_data = pd.DataFrame({
    "조사 항목": [
        "다른 일에 집중하기 어려움",
        "학업 및 업무 수행 어려움"
    ],
    "과의존 위험군": [2.96, 2.47],
    "일반사용자군": [1.99, 1.68]
})

# 1. 데이터 개요
st.header("1. 데이터 개요")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("연도별 자료", "5년")

with col2:
    st.metric("조사 항목", "2개")

with col3:
    st.metric("집단 비교", "2개")

# 2. 연도별 과의존 위험군 비율
st.header("2. 연도별 스마트폰 과의존 위험군 비율")

st.line_chart(
    rate_data.set_index("연도"),
    y="과의존 위험군 비율"
)

st.write(
    "2021년 37.0%였던 청소년 스마트폰 과의존 위험군 비율은 "
    "2025년 43.0%로 증가했다."
)

# 3. 집중도 및 학업 관련 어려움 비교
st.header("3. 과의존 위험군과 일반사용자군 비교")

chart_data = score_data.set_index("조사 항목")

st.bar_chart(chart_data)

st.caption("단위: 점 (4점 만점)")

st.write(
    "두 조사 항목 모두 과의존 위험군의 점수가 "
    "일반사용자군보다 높게 나타났다."
)

# 4. 데이터 확인
st.header("4. 분석에 사용한 자료")

st.subheader("연도별 과의존 위험군 비율")
st.dataframe(rate_data, use_container_width=True)

st.subheader("집단별 집중 및 학업 관련 점수")
st.dataframe(score_data, use_container_width=True)

# 5. 결과 해석
st.header("5. 최종 분석 결과")

st.success(
    "스마트폰 과의존 위험군은 일반사용자군보다 "
    "집중하기 어려움과 학업 수행 어려움의 점수가 높았다."
)

st.write("""
이번 분석을 통해 스마트폰 과의존과 학업 집중도 사이에
관련성이 있을 수 있다는 점을 확인했다.

다만 집단별 평균 점수만으로 스마트폰 중독이
집중력 저하의 직접적인 원인이라고 단정할 수는 없다.
""")

# 6. 한계
st.header("6. 연구의 한계")

st.write("""
- 기존 공공기관 통계자료를 활용했기 때문에 분석할 수 있는 항목이 제한적이다.
- 스마트폰 과의존 외에도 수면시간이나 공부 환경 등이 집중도에 영향을 줄 수 있다.
- 조사 결과만으로 원인과 결과를 확실하게 구분하기 어렵다.
- 조사 대상과 조사 방법에 따라 결과가 달라질 수 있다.
""")

# 출처
st.divider()

st.subheader("📚 데이터 출처")

st.write("과학기술정보통신부 · 한국지능정보사회진흥원(NIA)")
st.markdown(
    "[한국지능정보사회진흥원 공식 홈페이지](https://www.nia.or.kr/)"
)

st.caption(
    "※ 본 앱은 공공기관의 조사 통계를 정리한 교육용 분석 자료입니다."
)
