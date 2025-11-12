
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

BASELINE = 1.0

def work_relatedness_single(burden, age, duration):
    extra = (burden - BASELINE) * duration
    denom = BASELINE * max(age - 30.0, 0.0) + extra
    if denom <= 0:
        return 0.0
    return np.clip(extra / denom, 0.0, 1.0)

st.title("업무관련성(WR) 시뮬레이터")

# 슬라이더
age = st.slider("Age", 40, 75, 45, 1)
burden = st.slider("Burden (신체부담정도)", 1, 10, 5, 1)
duration = st.slider("Duration (종사기간, 년)", 0.5, 35.0, 5.0, 0.5)
ref_wr = st.slider("기준선 Ref WR", 0.0, 1.0, 0.5, 0.01)
x_choice = st.selectbox("Sweep 변수", ["Age", "Burden", "Duration"])

# Sweep 결과 계산
if x_choice == "Age":
    xs = np.arange(40, 76, 1)
    wrs = [work_relatedness_single(burden, x, duration) for x in xs]
elif x_choice == "Burden":
    xs = np.arange(1, 11, 1)
    wrs = [work_relatedness_single(x, age, duration) for x in xs]
else:
    xs = np.arange(0.5, 35.5, 0.5)
    wrs = [work_relatedness_single(burden, age, x) for x in xs]

current_wr = work_relatedness_single(burden, age, duration)

# 현재 WR을 시각적으로 강조
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.metric(
        label="📊 현재 설정 WR (Work Relatedness)",
        value=f"{current_wr:.3f}",
        delta=f"{(current_wr - ref_wr):.3f} vs Ref WR",
        delta_color="normal"
    )

    # WR 수준에 따른 시각적 피드백
    if current_wr >= 0.7:
        st.success("🔴 높은 업무관련성")
    elif current_wr >= 0.4:
        st.warning("🟡 중간 업무관련성")
    else:
        st.info("🟢 낮은 업무관련성")

# 그래프
fig, ax = plt.subplots()
ax.plot(xs, wrs, label=f"WR vs {x_choice}")
ax.axhline(ref_wr, color="red", linestyle="--", label=f"Ref WR={ref_wr:.2f}")
ax.set_ylim(0, 1)
ax.set_xlabel(x_choice)
ax.set_ylabel("WR")
ax.grid(True, alpha=0.3)
ax.legend()
st.pyplot(fig)
