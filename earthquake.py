import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd

# 스트림릿 페이지 제목 설정
st.title("📍 지진/클러스터링 결과 지도 시각화")

# ==========================================
# [수정 영역] 실제 가지고 계신 데이터 파일명을 적어주세요!
# 예: "earthquake.csv" 또는 "C:/earthquake/my_data.csv"
# ==========================================
try:
    # 한글 깨짐 방지를 위해 encoding='cp949' 또는 'utf-8-sig'를 추가할 수 있습니다.
    df_new = pd.read_csv("earthquake.csv") 
except FileNotFoundError:
    st.error("⚠️ 데이터 파일을 찾을 수 없습니다. 파일명을 올바르게 입력했는지 확인해주세요.")
    st.stop()  # 파일을 찾지 못하면 아래 코드를 실행하지 않고 멈춥니다.


# 데이터 샘플링 (전체 데이터가 5000개보다 적을 경우를 대비한 안전 코드 추가)
sample_size = min(5000, len(df_new))
df_sample = df_new.sample(sample_size, random_state=42)
colors = {0: 'red', 1: 'blue', 2: 'green'}

# 지도 초기화
m = folium.Map(location=[0, 0], zoom_start=2)

# 지도에 마커 추가 
for idx, row in df_sample.iterrows():
    cluster = row['cluster']
    marker_color = colors.get(cluster, 'gray') 
    
    folium.CircleMarker(
        location=[row['위도'], row['경도']],
        radius=3, 
        color=marker_color,
        fill=True, 
        fill_color=marker_color
    ).add_to(m)

# 스트림릿 화면에 지도 렌더링
st_folium(m, width=800, height=600)