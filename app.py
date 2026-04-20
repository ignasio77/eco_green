import json
from pathlib import Path

import streamlit as st


CONFIG_PATH = Path("config.json")
DEFAULT_TARGET_RATE = 1300.0
CURRENT_USD_KRW_RATE = 1365.25


def load_target_rate() -> float:
    if not CONFIG_PATH.exists():
        return DEFAULT_TARGET_RATE

    try:
        with CONFIG_PATH.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return float(data.get("target_exchange_rate", DEFAULT_TARGET_RATE))
    except (json.JSONDecodeError, TypeError, ValueError):
        return DEFAULT_TARGET_RATE


def save_target_rate(target_rate: float) -> None:
    payload = {"target_exchange_rate": target_rate}
    with CONFIG_PATH.open("w", encoding="utf-8") as file:
        json.dump(payload, file, ensure_ascii=False, indent=2)


st.title("나만의 경제 비서")

st.metric(
    label="원/달러 환율 (USD/KRW)",
    value=f"{CURRENT_USD_KRW_RATE:,.2f}원",
)

target_rate = st.number_input(
    "알림을 받을 목표 환율",
    min_value=0.0,
    value=load_target_rate(),
    step=0.1,
    format="%.2f",
)

if st.button("설정 저장"):
    save_target_rate(target_rate)
    st.success(f"목표 환율 {target_rate:,.2f}원이 config.json에 저장되었습니다.")
