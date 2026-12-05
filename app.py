import streamlit as st
import random

st.set_page_config(
    page_title="化學館異常",
    layout="wide"
)

if "count" not in st.session_state:
    st.session_state.count = 0

if "current_anomaly" not in st.session_state:
    st.session_state.current_anomaly = False

images = {
    "normal":
    "https://github.com/minging9697-tech/-/raw/main/front_0_end.jpg?raw=true",

    "anomaly":
    "https://github.com/minging9697-tech/-/raw/main/front_1.jpg?raw=true",
}

st.title("🏫 深夜化學館")

st.write("請找出異常")

if st.button("產生新畫面"):
    st.session_state.current_anomaly = random.choice([True, False])

if st.session_state.current_anomaly:
    st.image(images["anomaly"])
else:
    st.image(images["normal"])

answer = st.radio(
    "是否有異常？",
    ["Y", "N"]
)

if st.button("確認答案"):

    real = st.session_state.current_anomaly

    correct = (
        (real and answer == "Y")
        or
        (not real and answer == "N")
    )

    if correct:

        st.success("正確")

        st.session_state.count += 1

    else:

        st.error("錯誤，重新開始")

        st.session_state.count = 0

st.metric(
    "連續正確",
    st.session_state.count
)

if st.session_state.count >= 9:

    st.balloons()

    st.success("恭喜通關")
