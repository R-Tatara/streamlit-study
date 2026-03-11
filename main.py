import streamlit as st

# 参考：https://echarts.streamlit.app/

# ページ全体の設定（タイトル、レイアウト、アイコン）
st.set_page_config(
    page_title="Dashboard Sample",
    layout="wide",
    page_icon=":material/graph_4:"
)

# 各ページの定義（default=True はデフォルト表示ページ）
# iconはMaterial Design Iconsを使用 (https://fonts.google.com/icons?icon.style=Outlined)
home = st.Page("pages/home.py", title="Home", default=True, icon=":material/home:")
sub = st.Page("pages/sub.py", title="Sub", icon=":material/settings:")

# サイドバーにナビゲーションを表示
streamlit_page = st.navigation([home, sub])

streamlit_page.run()