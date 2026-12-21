import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

# 1. กำหนดค่าเริ่มต้นใน session_state ถ้ายังไม่มี
for i in range(1, 11):
    key = f"ans{i}_val"
    if key not in st.session_state:
        st.session_state[key] = ""


# 📌 ฟังก์ชันเคลียร์ค่าเมื่อกดปุ่มเริ่มใหม่
def reset_game():
    for i in range(1, 11):
        st.session_state[f"ans{i}_val"] = ""
    st.session_state.start = time.time()  # เริ่มเวลาใหม่
    st.session_state.is_ended = False  # ปิด Dialog


# ----------------------------------------------------
# 📌 ฟังก์ชัน MessageBox (Dialog)
# ----------------------------------------------------
@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10):
    st.balloons()
    score = 0

    user_answers = [
        ans1, ans2, ans3, ans4, ans5,
        ans6, ans7, ans8, ans9, ans10
    ]
    correct_answers = [
        "apple", "fish", "banana", "avocado", "blueberry",
        "mango", "strawberry", "orange", "watermelon", "pineapple"
    ]

    for idx, (u_ans, c_ans) in enumerate(zip(user_answers, correct_answers), start=1):
        cleaned = u_ans.strip().lower()
        if cleaned == c_ans:
            st.success(f"✅ ข้อ {idx}: ถูกต้อง")
            score += 1
        else:
            st.error(f"❌ ข้อ {idx}: ยังไม่ถูกต้อง (คุณตอบ '{cleaned}')")

    st.info(f"🏆 ได้คะแนนรวม: {score} คะแนน")

    if score >= 5:
        st.success("🎉 You win!")
    else:
        st.error("💀 You lose!")


# ----------------------------------------------------
# 1. ปุ่มเริ่มเล่นเกม
# ----------------------------------------------------
st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

# 2. แถบแสดงเวลานับถอยหลัง
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(60 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

# 3. ช่องรับคำตอบ
ans1 = st.text_input(
    "ข้อ 1: An `a _ _ l e` a day keeps the doctor away. 🍎",
    value=st.session_state.ans1_val,
)
ans2 = st.text_input(
    "ข้อ 2: Cats love to eat `f _ s h`. 🐟",
    value=st.session_state.ans2_val,
)
ans3 = st.text_input(
    "ข้อ 3: Monkey love 'b_n__a'🍌",
    value=st.session_state.ans3_val,
)
ans4 = st.text_input(
    "ข้อ 4: 'av__ad_' from mexico. 🥑",
    value=st.session_state.ans4_val,
)
ans5 = st.text_input(
    "ข้อ 5: 'bl__b_r_y' is not even blue. 🫐",
    value=st.session_state.ans5_val,
)
ans6 = st.text_input(
    "ข้อ 6: 'm_ng_' is popular among gen alpha. 🥭 ",
    value=st.session_state.ans6_val,
)
ans7 = st.text_input(
    "ข้อ 7: 'st__b_rr_' is not a berry. 🍓 ",
    value=st.session_state.ans7_val,
)
ans8 = st.text_input(
    "ข้อ 8: the thai gen Z's slang of 'or__g_' use to call one of the thai politic party. 🍊 ",
    value=st.session_state.ans8_val,
)
ans9 = st.text_input(
    "ข้อ 9: 'w_t__m_lo_' is popular in africa. 🍉 ",
    value=st.session_state.ans9_val,
)
ans10 = st.text_input(
    "ข้อ 10: apple pen 'p_ne_p_le' pen. 🍍",
    value=st.session_state.ans10_val,
)

# อัปเดตค่าล่าสุดเข้าตัวแปร
st.session_state.ans1_val = ans1
st.session_state.ans2_val = ans2
st.session_state.ans3_val = ans3
st.session_state.ans4_val = ans4
st.session_state.ans5_val = ans5
st.session_state.ans6_val = ans6
st.session_state.ans7_val = ans7
st.session_state.ans8_val = ans8
st.session_state.ans9_val = ans9
st.session_state.ans10_val = ans10

# 4. ปุ่มส่งคำตอบ
if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

# 5. แสดง Dialog ผลลัพธ์
if st.session_state.get("is_ended", False):
    show_result_dialog(ans1, ans2, ans3, ans4, ans5, ans6, ans7, ans8, ans9, ans10)

st.divider()
st.write("นาย ศุภกันต์ ม่วงทอง เลขที่ 24 ม.4/5")
