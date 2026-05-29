import streamlit as st

st.title("🧮 계산기")

# 숫자 입력
num1 = st.number_input("첫 번째 숫자", value=0.0)
num2 = st.number_input("두 번째 숫자", value=0.0)

# 연산 선택
operation = st.selectbox(
    "연산",
    ["+", "-", "*", "/"]
)

# 계산
if st.button("계산"):

    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            result = "0으로 나눌 수 없습니다."
        else:
            result = num1 / num2

    st.success(f"결과: {result}")
