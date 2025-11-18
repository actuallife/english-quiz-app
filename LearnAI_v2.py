import streamlit as st

st.title("英文單字小測驗 English Vocabulary Quiz")
st.write("一次一題，選出正確的中文意思。")

# 1. 題庫：5 個單字與 4 個選項（其中一個正確）
questions = [
    {
        "word": "apple",
        "options": ["蘋果", "香蕉", "桌子", "老師"],
        "answer": "蘋果",
    },
    {
        "word": "book",
        "options": ["書本", "鞋子", "電腦", "杯子"],
        "answer": "書本",
    },
    {
        "word": "teacher",
        "options": ["老師", "學生", "醫生", "司機"],
        "answer": "老師",
    },
    {
        "word": "happy",
        "options": ["開心的", "生氣的", "累的", "無聊的"],
        "answer": "開心的",
    },
    {
        "word": "rain",
        "options": ["下雨", "晴天", "刮風", "下雪"],
        "answer": "下雨",
    },
]

# 2. 初始化狀態（第幾題、目前分數）
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
    st.session_state.score = 0

total_questions = len(questions)

# 3. 如果題目答完了，顯示結果與重新開始按鈕
if st.session_state.current_q >= total_questions:
    st.subheader("測驗結束！")
    st.write(f"你的總分：{st.session_state.score} / {total_questions}")
    
    if st.button("重新開始測驗"):
        st.session_state.current_q = 0
        st.session_state.score = 0
    st.stop()

# 4. 顯示目前這一題
q_index = st.session_state.current_q
q = questions[q_index]

st.subheader(f"第 {q_index + 1} 題：單字「{q['word']}」是什麼意思？")
selected_option = st.radio("請選擇中文意思：", q["options"])

# 5. 按下送出後，判斷對錯、更新分數與題號
if st.button("送出答案"):
    if selected_option == q["answer"]:
        st.success("答對了！")
        st.session_state.score += 1
    else:
        st.error(f"答錯了！正確答案是：{q['answer']}")

    st.write(f"目前分數：{st.session_state.score} / {total_questions}")
    # 進入下一題
    st.session_state.current_q += 1
