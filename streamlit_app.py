import streamlit as st
import re

# 初始化 session state
if 'submitted' not in st.session_state:
    st.session_state.submitted = False
if 'confirmed' not in st.session_state:
    st.session_state.confirmed = False

st.title("銀行賬戶登記系統")
st.write("請輸入你的銀行賬戶")

# 輸入框
account = st.text_input("銀行賬號 (只能輸入數字)", type="password")
confirm_account = st.text_input("確認銀行賬號", type="password")

# 驗證
is_valid = False
if account and confirm_account:
    if re.match(r'^\d+$', account) and re.match(r'^\d+$', confirm_account):
        if account == confirm_account:
            is_valid = True
        else:
            st.error("銀行賬號與確認賬號不匹配")
    else:
        st.error("銀行賬號只能包含數字")

# 送出按鈕
if is_valid:
    if st.button("送出"):
        st.session_state.submitted = True

# 確認對話框
if st.session_state.submitted and not st.session_state.confirmed:
    st.warning("請確認您要提交的銀行賬號：{}".format(account)+"。提交後若發現錯誤，請私訊我。")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("確認"):
            st.session_state.confirmed = True
            st.session_state.submitted = False  # 重置
            st.success("銀行賬號已成功提交！")
    with col2:
        if st.button("返回"):
            st.session_state.submitted = False
            st.info("已取消提交")
