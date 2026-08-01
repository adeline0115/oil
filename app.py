import streamlit as st
import pandas as pd
from datetime import datetime
import pytz

# 設定頁面標題與圖示
st.set_page_config(page_title="加油紀錄小幫手", page_icon="⛽")

# 初始化 session_state 來儲存歷史紀錄
if 'records' not in st.session_state:
    st.session_state.records = []

st.title("⛽ 加油紀錄小幫手")
st.markdown("輸入油價與公升數，系統將自動帶入今日時間並計算總價！")

st.divider()

# 獲取台灣當地時間
tz = pytz.timezone('Asia/Taipei')
now = datetime.now(tz)
current_date = now.strftime("%Y-%m-%d")
current_time = now.strftime("%H:%M:%S")

# 顯示自動帶入的日期與時間
st.info(f"**📅 今日日期：** {current_date} ｜ **⏰ 現在時間：** {current_time}")

# 建立輸入欄位
col1, col2 = st.columns(2)

with col1:
    price_per_liter = st.number_input("⛽ 每公升油價 (元)", min_value=0.0, value=29.0, step=0.1, format="%.1f")

with col2:
    liters_filled = st.number_input("💧 加油公升數 (L)", min_value=0.0, value=10.0, step=0.1, format="%.2f")

# 自動計算總價
total_price = price_per_liter * liters_filled

# 顯示即時計算結果
st.markdown(f"### 💰 總價： **{total_price:.0f}** 元")

# 儲存按鈕
if st.button("💾 儲存今日紀錄", use_container_width=True):
    if liters_filled > 0 and price_per_liter > 0:
        # 將資料加入暫存字典
        new_record = {
            "日期": current_date,
            "時間": current_time,
            "油價單價 (元/L)": price_per_liter,
            "公升數 (L)": liters_filled,
            "總價 (元)": round(total_price, 0)
        }
        st.session_state.records.append(new_record)
        st.success("✅ 紀錄已成功儲存！")
    else:
        st.warning("⚠️ 請確認油價與公升數是否大於 0")

st.divider()

# 顯示歷史紀錄
st.subheader("📋 你的加油歷史紀錄")

if st.session_state.records:
    # 將字典轉換為 Pandas DataFrame 呈現
    df = pd.DataFrame(st.session_state.records)
    st.dataframe(df, use_container_width=True)
    
    # 計算歷史總花費與總公升數
    total_spent = df["總價 (元)"].sum()
    total_liters = df["公升數 (L)"].sum()
    
    st.markdown(f"**累積加油總花費：** {total_spent:.0f} 元")
    st.markdown(f"**累積加油總公升數：** {total_liters:.2f} L")
else:
    st.write("目前還沒有任何紀錄喔，趕快新增第一筆吧！")
