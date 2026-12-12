from pathlib import Path
from html import escape
import random

import pandas as pd
import streamlit as st
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="기사 인터뷰 문장 보기", page_icon="📰", layout="wide")

DATA_FILE = Path(__file__).parent / "interview.xlsx"
INTERVAL_MS = 30_000

st.markdown(
    """
    <style>
      html, body, [data-testid="stAppViewContainer"] { height: 100%; }
      [data-testid="stAppViewContainer"] { background: #101114; color: #f5f4f0; }
      [data-testid="stHeader"], [data-testid="stToolbar"] { display: none; }
      [data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: 100% !important; }
      .stage { min-height: 100vh; display: flex; flex-direction: column; justify-content: center;
               align-items: center; padding: 4vh 5vw 11vh; box-sizing: border-box; }
      .quote { width: min(100%, 1500px); font-family: "Noto Sans KR", "Malgun Gothic", sans-serif;
               font-size: 36px; font-weight: 500; line-height: 1.65;
               letter-spacing: -0.045em; text-align: center; white-space: pre-wrap; word-break: keep-all; }
      .meta { margin-top: 5vh; font-family: "Noto Sans KR", "Malgun Gothic", sans-serif;
              color: #aaa9a5; font-size: 21px; letter-spacing: .02em; }
      .counter { position: fixed; right: 3vw; bottom: 2vh; color: #777; font-size: 14px; }
      @media (max-width: 900px) { .stage { padding: 3vh 5vw 11vh; } }
    </style>
    """,
    unsafe_allow_html=True,
)

@st.cache_data
def load_articles():
    # 원본 시트 구조: A=날짜, B=시각, C=매체명, D=기사 내용
    df = pd.read_excel(DATA_FILE, sheet_name=0, header=None, usecols="A:D", engine="openpyxl")
    df = df.iloc[:, [0, 2, 3]].copy()
    df.columns = ["date", "media", "content"]
    df = df.dropna(subset=["content"])
    df["content"] = df["content"].astype(str).str.strip()
    df = df[df["content"] != ""]
    return df.reset_index(drop=True)

articles = load_articles()
if articles.empty:
    st.error("표시할 기사 내용이 없습니다.")
    st.stop()

if "index" not in st.session_state:
    st.session_state.index = 0
if "playing" not in st.session_state:
    st.session_state.playing = True
if "order" not in st.session_state or len(st.session_state.order) != len(articles):
    st.session_state.order = random.sample(range(len(articles)), len(articles))


def move_next():
    if st.session_state.index + 1 >= len(articles):
        # 모든 기사를 한 번씩 보여준 뒤 새 무작위 순서를 만듭니다.
        st.session_state.order = random.sample(range(len(articles)), len(articles))
        st.session_state.index = 0
    else:
        st.session_state.index += 1


# 자동 새로고침은 실행 중일 때만 켜고, 30초마다 무작위 순서의 다음 문장으로 이동합니다.
if st.session_state.playing:
    st_autorefresh(interval=INTERVAL_MS, key="article_rotation")
    if st.session_state.get("refresh_seen", False):
        move_next()
    st.session_state.refresh_seen = True
else:
    st.session_state.refresh_seen = False

row = articles.iloc[st.session_state.order[st.session_state.index]]
content = escape(str(row["content"]))
date_value = row["date"]
if pd.isna(date_value):
    date_text = ""
elif isinstance(date_value, pd.Timestamp):
    date_text = date_value.strftime("%Y.%m.%d")
else:
    date_text = str(date_value).split(" ")[0]
media_text = "" if pd.isna(row["media"]) else str(row["media"]).strip()
meta_text = " · ".join(part for part in (date_text, media_text) if part)

st.markdown(
    f'<main class="stage"><div class="quote">{content}</div>'
    f'<div class="meta">{meta_text}</div>'
    f'<div class="counter">{st.session_state.index + 1} / {len(articles)}</div></main>',
    unsafe_allow_html=True,
)

# 화면 이동용 키보드 조작과 재생/일시정지
left, middle, right = st.columns([1, 2, 1])
with left:
    if st.button("← 이전", use_container_width=True):
        st.session_state.index = (st.session_state.index - 1) % len(articles)
        st.session_state.refresh_seen = False
        st.rerun()
with middle:
    label = "일시정지" if st.session_state.playing else "재생"
    if st.button(label, use_container_width=True):
        st.session_state.playing = not st.session_state.playing
        st.session_state.refresh_seen = False
        st.rerun()
with right:
    if st.button("다음 →", use_container_width=True):
        move_next()
        st.session_state.refresh_seen = False
        st.rerun()

st.markdown(
    "<style>div[data-testid='stHorizontalBlock'] { position: fixed; z-index: 1000; left: 50%; bottom: 2vh; "
    "transform: translateX(-50%); width: min(620px, 92vw); opacity: 1; "
    "background: rgba(24, 25, 29, .96); border: 1px solid #55575e; border-radius: 16px; "
    "padding: 8px 12px; box-sizing: border-box; } "
    "div[data-testid='stHorizontalBlock'] button { min-height: 52px; color: #fff !important; "
    "background: #34363d !important; border: 1px solid #777a83 !important; "
    "font-size: 18px !important; font-weight: 600 !important; } "
    "div[data-testid='stHorizontalBlock'] button:hover { background: #4b4e57 !important; }</style>",
    unsafe_allow_html=True,
)
