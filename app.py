import streamlit as st

st.title("나만의 웹 스크레이퍼")

url = st.text_input("URL 주소")
css_selector = st.text_input("CSS 선택자")

if st.button("스크레이핑 시작"):
    st.write("스크레이핑을 시작합니다.")
