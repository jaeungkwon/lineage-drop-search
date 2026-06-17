import streamlit as st
import pandas as pd

# ---------------------------------------------------------
# [1] 페이지 기본 설정
# ---------------------------------------------------------
st.set_page_config(page_title="아이템 드랍 검색기", page_icon="⚔️", layout="wide")

st.title("⚔️ 리니지 아이템 드랍 검색기")
st.markdown("찾고 싶은 **아이템**, **몬스터**, 혹은 **지역**을 입력하세요.")

# ---------------------------------------------------------
# [2] 데이터 연동 설정 (구글 스프레드시트 실시간 연동)
# ---------------------------------------------------------
# 아래에 구글 시트에서 복사한 CSV 링크를 " " 사이에 붙여넣으세요.
GOOGLE_SHEET_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR1w8NSrELHeZCbZtPfUrylU0w3TqkxB1kkJ3zdLJ2UchNgngU6191mMIJTXxK8ZQ/pub?output=csv"

@st.cache_data(ttl=10) # 10초마다 구글 시트 데이터를 새로 읽어옵니다. (실시간 반영의 핵심!)
def load_data(url):
    try:
        # 구글 시트의 CSV 링크를 읽어서 표(Dataframe) 형태로 가져옵니다.
        df = pd.read_csv(url)
        return df
    except Exception as e:
        # 주소가 잘못되었을 때 표시할 오류 메시지
        return pd.DataFrame()

# 데이터 불러오기
if GOOGLE_SHEET_CSV_URL == "여기에_구글시트_CSV_링크를_붙여넣으세요":
    st.warning("⚠️ 현재는 테스트용 임시 데이터입니다. 코드 파일에 구글 시트 링크를 연결해주세요!")
    # 테스트용 임시 데이터
    df = pd.DataFrame({
        "몬스터": ["늑대인간", "펑거스", "사악한 셀로브", "냉한의 라이칸스로프", "장로"],
        "지역": ["아덴대륙", "침묵의 동굴", "글루디오 던전 2층", "얼음 수정 동굴", "말하는 섬(필드)"],
        "아이템": ["비늘 갑옷", "에바의 유산", "할파스의 집념", "얼어붙은 여인의 눈물", "블랙 엔트의 껍질"],
        "드랍강도": [10000, 10000, 90000, 10000, 10000]
    })
else:
    df = load_data(GOOGLE_SHEET_CSV_URL)

# ---------------------------------------------------------
# [3] 검색 및 화면 출력 로직
# ---------------------------------------------------------
# 검색창 만들기
search_keyword = st.text_input("🔍 검색어 입력 (예: 얼어붙은 여인, 글루디오, 펑거스)", "")

# 데이터가 성공적으로 불러와졌을 때만 아래 로직 실행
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
    # 표 출력 (인덱스 번호 숨기기, 화면 너비 꽉 채우기)
    st.dataframe(result_df, use_container_width=True, hide_index=True)
else:
    st.error("데이터를 불러오지 못했습니다. 구글 시트 링크가 정확한지 확인해주세요.")
