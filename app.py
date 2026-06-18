import streamlit as st
import pandas as pd

# ---------------------------------------------------------
# [1] 페이지 기본 설정
# ---------------------------------------------------------
st.set_page_config(page_title="크라켄서버 드랍 검색기", page_icon="🦑", layout="wide")

# 제목 변경
st.title("🦑 크라켄서버 드랍 검색기")
st.markdown("찾고 싶은 **아이템**, **몬스터**, 혹은 **지역**을 입력하세요.")

# ---------------------------------------------------------
# [2] 데이터 연동 설정 (구글 스프레드시트 실시간 연동)
# ---------------------------------------------------------
# 작성하셨던 구글 시트 CSV 링크 유지
GOOGLE_SHEET_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR1w8NSrELHeZCbZtPfUrylU0w3TqkxB1kkJ3zdLJ2UchNgngU6191mMIJTXxK8ZQ/pub?output=csv"

@st.cache_data(ttl=10) # 10초마다 구글 시트 데이터를 새로 읽어옵니다.
def load_data(url):
    try:
        df = pd.read_csv(url)
        return df
    except Exception as e:
        return pd.DataFrame()

# 데이터 불러오기
df = load_data(GOOGLE_SHEET_CSV_URL)

# 혹시 구글 시트 링크가 일시적으로 안 열릴 때 보여줄 임시 데이터 (구조 변경 반영)
if df.empty:
    st.warning("⚠️ 데이터를 불러오지 못해 임시 데이터를 보여줍니다. 구글 시트를 확인해주세요.")
    df = pd.DataFrame({
        "출몰 지역": ["지배의 탑 8층", "라스타바드 마령군왕", "지배의 탑 3층", "지배의 탑 정상", "지배의 탑 정상"],
        "몬스터": ["어둠의 나이트발드", "마령군왕 라이아", "공포의 뱀파이어", "사신 그림 리퍼", "사신 그림 리퍼"],
        "드랍아이템": ["나이트발드의 각반", "갑옷 마법 주문서", "뱀파이어의 망토", "퓨어 엘릭서", "사신의 숨결"],
        "몬스터등급": ["★★★★", "★★★", "★★★★", "일반", "일반"]
    })

# ---------------------------------------------------------
# [3] 검색 및 화면 출력 로직
# ---------------------------------------------------------
# 검색어 예시도 새 데이터에 맞게 변경
search_keyword = st.text_input("🔍 검색어 입력 (예: 나이트발드, 지배의 탑, 퓨어 엘릭서, ★)", "")

if not df.empty:
    if search_keyword:
        # 데이터의 모든 열을 텍스트로 바꾸고, 검색어가 포함된 행만 필터링합니다.
        condition = df.astype(str).apply(lambda col: col.str.contains(search_keyword, case=False, na=False))
        result_df = df[condition.any(axis=1)]
    else:
        # 검색어가 없으면 전체 데이터 보여주기
        result_df = df

    # 결과 출력
    st.subheader(f"총 {len(result_df)}개의 결과를 찾았습니다.")
    st.dataframe(result_df, use_container_width=True, hide_index=True)
