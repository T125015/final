import streamlit as st
import pandas as pd

st.set_page_config(page_title="漁業産出額")
st.balloons()
st.title('日本の漁業産出額・養殖業産出額')
df = pd.read_csv('FEH_FISH_DATA.csv')

with st.sidebar:
    st.header('表示設定')
    categories = df.columns.tolist()
    categories.remove('年次')
    selected_cats = st.multiselect(
        '表示する区分を選択',
        categories,
        default=['海面漁業', '海面養殖業']
    )

df_display = df.set_index('年次')

st.header('1.産出額の推移(単位：100万円)')
st.line_chart(df_display[selected_cats])

st.header('2.棒グラフでの比較(2016年)')
latest_data = df_display.loc[[2016], selected_cats]
st.bar_chart(latest_data.T)

st.header('3.データ一覧')
st.dataframe(df_display[selected_cats], use_container_width=True)

st.header('4.データから読み取れること')
st.success('「海面漁業」は全体的に減少傾向にあるが、変わらず最大の産出額を占めている。')