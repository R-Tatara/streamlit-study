from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


# ---------------------------------------
# テキスト表示系
st.title("h1 タイトル")
st.header("h2 ヘッダー")
st.subheader("h3 サブヘッダー")
st.text("プレーンテキスト")
st.markdown("**太字** _斜体_")
st.caption("キャプション")
st.code("print('hello')", language="python")
st.latex(r"E = mc^2")
st.divider() # 区切り線

# ---------------------------------------
# データ表示系
df = pd.DataFrame({
    "国": ["中国", "アメリカ", "日本", "ドイツ", "韓国", "インド", "イタリア", "台湾", "フランス", "タイ"],
    "市場規模(億USD)": [320, 210, 150, 130, 85, 70, 55, 50, 45, 35],
    "成長率(%)": [8.5, 3.2, 1.8, 2.5, 4.1, 12.3, 2.0, 3.8, 1.5, 6.7],
    "主要セグメント": [
        "PLC・サーボ", "ロボット・センサ", "CNC・サーボ", "PLC・産業用PC",
        "サーボ・インバータ", "PLC・HMI", "CNC・ロボット", "サーボ・モーションコントロール",
        "センサ・PLC", "PLC・インバータ",
    ],
    "競合密度": ["高", "高", "高", "中", "中", "低", "中", "中", "中", "低"],
})
st.dataframe(df) # インタラクティブテーブル
st.write("")  # 1行分の余白
st.metric("温度", "24°C", delta="+2°C")

# ---------------------------------------
# 入力ウィジェット系
# ボタン・トグル
clicked = st.button("実行")
toggled = st.toggle("有効化")

# テキスト入力
name = st.text_input("氏名", value="Ryosuke Tatara")
bio = st.text_area("詳細", height=150)

# 数値入力
age = st.number_input("年齢", min_value=0, max_value=120, value=25, step=1)
weight = st.slider("体重(kg)", 40.0, 100.0, 70.0, step=1.0)

# 選択系
option = st.selectbox("都道府県", ["東京", "大阪", "愛知"])
options = st.multiselect("趣味", ["読書", "ゴルフ", "旅行"])
color = st.radio("色", ["赤", "青", "緑"])
agree = st.checkbox("同意する")

# カスケードフィルタ（カテゴリ → サブカテゴリ → 商品）
product_catalog = {
    "食品": {
        "飲料": ["緑茶", "コーヒー"],
        "菓子": ["チョコレート", "クッキー"],
    },
    "家電": {
        "キッチン家電": ["電子レンジ", "炊飯器"],
        "生活家電": ["掃除機", "空気清浄機"],
    },
}
category = st.selectbox("カテゴリ", list(product_catalog.keys()))
subcategory = st.selectbox("サブカテゴリ", list(product_catalog[category].keys()))
product = st.selectbox("商品", product_catalog[category][subcategory])
st.write(f"選択: {category} > {subcategory} > {product}")

# 日付・時刻
date = st.date_input("日付")
time = st.time_input("時刻")

# ファイル
file = st.file_uploader("CSVアップロード", type=["csv", "xlsx"])

# カラーピッカー
hex_color = st.color_picker("色を選択", "#00f900")

# ---------------------------------------
# レイアウト系
# カラムレイアウト
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("売上", "¥1,000,000")
with col2:
    st.metric("利益", "¥200,000")
with col3:
    st.metric("利益率", "20%")

# タブ
tab1, tab2 = st.tabs(["グラフ", "データ"])
with tab1:
    st.line_chart([1, 3, 2, 4])
with tab2:
    st.dataframe(df)

# サイドバー
st.sidebar.title("設定")
mode = st.sidebar.selectbox("モード", ["A", "B", "C"])

# 展開・折りたたみ
with st.expander("詳細を見る"):
    st.write("ここに詳細説明を書く")

# ---------------------------------------
# フィードバック系・ステータス系
st.success("成功しました")
st.error("エラーが発生しました")
st.warning("注意してください")
st.info("参考情報です")

# プログレスバー
import time
bar = st.progress(0)
for i in range(100):
    bar.progress(i + 1)
    time.sleep(0.01)

# スピナー
with st.spinner("処理中..."):
    time.sleep(1)

# トースト通知（右上に一時表示）
st.toast("トースト通知")

# ---------------------------------------
# チャート系
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])

st.line_chart(chart_data)  # 折れ線グラフ
st.area_chart(chart_data)  # エリアチャート
st.bar_chart(chart_data)  # 棒グラフ
st.scatter_chart(chart_data, x="a", y="b")  # 散布図

# Plotly
fig = px.histogram(df, x="市場規模(億USD)")
st.plotly_chart(fig)

# 地図
st.map(pd.DataFrame({"lat": [35.68], "lon": [139.76]}))

# ---------------------------------------
# メディア系
image_path = Path(__file__).parent.parent / "assets" / "baymax.png"
st.image(image_path, caption="Baymax", width=200)
