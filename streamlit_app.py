import random
import streamlit as st
from datetime import datetime

st.set_page_config(page_title="AI 시대 진로 유형 챗봇", page_icon="🧭", layout="centered")

PASSWORD = "pnumis"
SCALE = {"매우 동의": 5, "동의": 4, "보통": 3, "비동의": 2, "매우 비동의": 1}

# ============================================================
# 디자인 (CSS)
# ============================================================
CSS = """
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');

html, body, .stApp, .stMarkdown, .stButton button, .stTextInput input,
.stDownloadButton button { font-family: 'Pretendard', sans-serif; }

.stApp { background: linear-gradient(180deg, #E3EDFF 0%, #F4F8FF 45%, #FFFFFF 100%); }
#MainMenu, footer, header { visibility: hidden; }
.block-container { max-width: 880px; padding-top: 2rem; padding-bottom: 4rem; }

/* 공통 칩 / 라벨 */
.chip { display:inline-block; padding:4px 14px; border-radius:999px; font-size:12px;
        font-weight:700; letter-spacing:.06em; background:#DCE8FF; color:#1D4ED8; }
.chip.dark { background:rgba(255,255,255,.16); color:#fff; }
.chip.line { background:#fff; border:1px solid #BFD3FF; color:#1D4ED8; font-weight:600;
             letter-spacing:0; font-size:13px; margin:0 6px 8px 0; }

/* 히어로 */
.hero { position:relative; overflow:hidden; text-align:center; padding:56px 28px 48px;
        border-radius:32px; color:#fff;
        background: radial-gradient(circle at 20% 10%, #60A5FA 0%, transparent 45%),
                    linear-gradient(135deg, #1D4ED8 0%, #2563EB 55%, #0B1B4D 120%);
        box-shadow: 0 24px 60px -20px rgba(37,99,235,.55); }
.hero h1 { font-size: 46px; line-height:1.2; font-weight:800; margin:18px 0 12px; color:#fff; }
.hero p { font-size:16px; opacity:.88; margin:0; color:#fff; }
.hero .big-bg { position:absolute; left:0; right:0; top:8px; font-size:150px; font-weight:900;
                color:rgba(255,255,255,.07); letter-spacing:.05em; pointer-events:none; }

/* 특징 행 */
.features { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; margin:22px 0 26px; }
.feature { text-align:center; padding:18px 8px; border-radius:20px; background:rgba(255,255,255,.75);
           border:1px solid #DCE7FF; }
.feature .ic { font-size:26px; }
.feature b { display:block; margin-top:6px; font-size:14px; color:#0B1B4D; }
.feature span { font-size:12px; color:#64748B; }

/* 흰색 카드 */
.card { background:rgba(255,255,255,.88); border:1px solid #DCE7FF; border-radius:24px;
        padding:24px 26px; box-shadow:0 12px 32px -18px rgba(37,99,235,.35); margin-bottom:18px; }
.card h4 { margin:0 0 10px; font-size:15px; color:#2563EB; font-weight:700; }
.card p { margin:0; color:#1E293B; line-height:1.65; font-size:15px; }
.sec-title { font-size:22px; font-weight:800; color:#0B1B4D; margin:30px 0 14px; }

/* 질문 카드 */
.qcard { background:#fff; border:1px solid #DCE7FF; border-radius:28px; padding:30px 30px 26px;
         box-shadow:0 18px 44px -22px rgba(37,99,235,.45); margin:12px 0 18px; }
.qtext { font-size:22px; font-weight:700; line-height:1.5; color:#0B1B4D; margin:14px 0 0; }

/* 진행 바 */
.pbar { height:10px; background:#DCE7FF; border-radius:999px; overflow:hidden; margin:10px 0 4px; }
.pbar > div { height:100%; border-radius:999px; background:linear-gradient(90deg,#60A5FA,#2563EB); }
.pcap { font-size:13px; color:#64748B; text-align:right; }

/* 버튼 (캡슐형) */
.stButton > button, .stDownloadButton > button {
    border-radius:999px; border:1.5px solid #2563EB; background:#fff; color:#1D4ED8;
    font-weight:700; padding:.65rem .3rem; transition:all .2s ease; }
.stButton > button p, .stDownloadButton > button p { color:inherit; }
.stButton > button:hover, .stDownloadButton > button:hover {
    background:#2563EB; color:#fff; border-color:#2563EB; transform:translateY(-2px);
    box-shadow:0 10px 22px -10px rgba(37,99,235,.7); }
.stButton > button:hover p, .stDownloadButton > button:hover p { color:#fff; }
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"],
.stDownloadButton > button[data-testid="stBaseButton-primary"] {
    background:linear-gradient(135deg,#2563EB,#1D4ED8); color:#fff; border:none; }
.stButton > button[kind="primary"] p, .stButton > button[data-testid="stBaseButton-primary"] p { color:#fff; }

/* 입력창 */
.stTextInput input { border-radius:999px; border:1.5px solid #BFD3FF; padding:.7rem 1.2rem; background:#fff; }
.stTextInput input:focus { border-color:#2563EB; box-shadow:0 0 0 3px rgba(37,99,235,.15); }

/* 채팅 말풍선 */
[data-testid="stChatMessage"] { background:#fff; border:1px solid #DCE7FF; border-radius:22px;
                                padding:14px 18px; }

/* 결과 히어로 */
.result-hero { border-radius:32px; padding:44px 32px; color:#fff; text-align:center;
               background: radial-gradient(circle at 80% 0%, #60A5FA 0%, transparent 45%),
                           linear-gradient(135deg,#2563EB 0%,#1E3A8A 100%);
               box-shadow:0 24px 60px -20px rgba(37,99,235,.6); margin-bottom:22px; }
.result-hero h2 { font-size:44px; font-weight:800; margin:14px 0 10px; color:#fff; }
.result-hero p { color:#fff; opacity:.9; font-size:16px; margin:0 0 14px; }

/* 점수 막대 */
.bar-row { display:flex; align-items:center; gap:12px; margin:12px 0; }
.bar-label { width:92px; font-size:14px; font-weight:600; color:#334155; }
.bar-track { flex:1; height:14px; border-radius:999px; background:#E4EDFF; overflow:hidden; }
.bar-fill { height:100%; border-radius:999px; background:#93B4F5; }
.bar-fill.top { background:linear-gradient(90deg,#3B82F6,#1D4ED8); }
.bar-val { width:44px; text-align:right; font-size:14px; font-weight:700; color:#0B1B4D; }

/* 네이비 섹션 (AI 역량) */
.navy { background:linear-gradient(160deg,#0B1B4D 0%,#14308A 100%); border-radius:30px;
        padding:34px 28px 28px; margin:26px 0 18px; }
.navy h3 { color:#fff; font-size:22px; font-weight:800; margin:10px 0 18px; }
.skills { display:grid; grid-template-columns:repeat(3,1fr); gap:14px; }
.skill { background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.18);
         border-radius:20px; padding:20px 18px; color:#fff; }
.skill .no { font-size:13px; font-weight:800; color:#93C5FD; }
.skill p { margin:8px 0 0; color:#fff; font-size:14.5px; line-height:1.6; }

/* AI 진단 */
.diag { display:flex; align-items:center; gap:28px; }
.ring { width:150px; height:150px; border-radius:50%; flex-shrink:0;
        display:flex; align-items:center; justify-content:center; }
.ring-in { width:112px; height:112px; border-radius:50%; background:#fff; display:flex;
           flex-direction:column; align-items:center; justify-content:center; }
.ring-in b { font-size:34px; color:#0B1B4D; line-height:1; }
.ring-in span { font-size:12px; color:#64748B; }
.grade { display:inline-block; padding:6px 16px; border-radius:999px; font-weight:800;
         font-size:14px; color:#fff; margin-bottom:10px; }

@media (max-width:700px) {
  .hero h1 { font-size:32px; } .hero .big-bg { font-size:90px; }
  .features { grid-template-columns:repeat(2,1fr); }
  .skills { grid-template-columns:1fr; }
  .diag { flex-direction:column; text-align:center; }
  .result-hero h2 { font-size:32px; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def html(s: str):
    st.markdown(s, unsafe_allow_html=True)


# ============================================================
# 데이터
# ============================================================
ICONS = {"모험가형": "🚀", "안정추구형": "🛡️", "전문가형": "🔬",
         "리더형": "👑", "창의가형": "🎨", "사회공헌형": "🌱"}

TYPES = {
    "모험가형": {
        "desc": "새로운 도전과 변화를 즐기며 불확실성 속에서 기회를 찾는 유형입니다.",
        "strength": "추진력, 도전정신, 빠른 적응력",
        "caution": "꾸준함과 리스크 관리가 필요합니다.",
        "jobs": "창업가, 스타트업 구성원, 해외영업, 신사업 기획",
        "ai_skills": ["AI 도구를 활용한 빠른 프로토타이핑·시장 검증",
                      "불확실한 상황에서의 전략적 의사결정",
                      "글로벌·현장 네트워크와 관계 구축력"],
        "safe_jobs": "AI 스타트업 창업가, 신사업 개발 PM, 해외 시장 개척 담당, 벤처캐피탈 심사역",
    },
    "안정추구형": {
        "desc": "예측 가능한 환경과 안정적인 보상, 균형 잡힌 삶을 중시하는 유형입니다.",
        "strength": "성실성, 책임감, 꾸준함",
        "caution": "변화 상황에 대한 대응력을 키우면 좋습니다.",
        "jobs": "공무원, 공기업, 금융권, 회계·세무, 대기업 사무직",
        "ai_skills": ["업무 자동화 도구(RPA, AI) 활용 능력",
                      "AI 결과의 정확성·규정 준수 검증 능력",
                      "변화에 대한 지속적 재학습 태도"],
        "safe_jobs": "AI 거버넌스·내부통제 담당, 리스크·컴플라이언스 관리자, 정책 기획 공무원, 감사·인증 전문가",
    },
    "전문가형": {
        "desc": "한 분야를 깊이 파고들어 최고 수준의 전문성을 쌓고 싶어 하는 유형입니다.",
        "strength": "분석력, 몰입, 학습 능력",
        "caution": "협업과 소통 역량을 함께 키우면 좋습니다.",
        "jobs": "데이터 분석가, 연구원, 개발자, 컨설턴트",
        "ai_skills": ["도메인 지식과 AI(데이터·모델)를 결합하는 능력",
                      "AI 산출물에 대한 비판적 검증과 책임 판단",
                      "전문 지식을 쉽게 설명하는 커뮤니케이션"],
        "safe_jobs": "AI 윤리·신뢰성 전문가, 도메인 특화 AI 설계자, 의사결정형 컨설턴트, 연구개발(R&D) 책임자",
    },
    "리더형": {
        "desc": "사람을 이끌고 조직의 목표를 달성하며 영향력을 넓히고 싶어 하는 유형입니다.",
        "strength": "리더십, 의사결정, 설득력",
        "caution": "구성원의 의견을 경청하는 태도가 필요합니다.",
        "jobs": "경영관리, 프로젝트 매니저, 마케팅 총괄, 인사 담당",
        "ai_skills": ["사람과 AI가 협업하는 팀 설계·운영 능력",
                      "데이터 기반 의사결정과 최종 책임 의식",
                      "변화관리와 구성원 동기부여"],
        "safe_jobs": "조직문화·변화관리 리더, 경영 전략가, 협상·갈등조정 전문가, AI 도입 총괄 PM",
    },
    "창의가형": {
        "desc": "자유롭게 아이디어를 내고 자신만의 방식으로 새로운 것을 만드는 유형입니다.",
        "strength": "상상력, 독창성, 기획력",
        "caution": "아이디어를 실행하고 마무리하는 힘이 필요합니다.",
        "jobs": "콘텐츠 기획, 디자이너, 브랜드 마케터, 서비스 기획",
        "ai_skills": ["생성형 AI를 활용한 프롬프트·콘텐츠 제작 능력",
                      "AI가 흉내 내기 어려운 고유한 관점과 스토리텔링",
                      "취향·감성에 대한 안목(큐레이션)"],
        "safe_jobs": "크리에이티브 디렉터, 브랜드 스토리텔러, 경험(UX) 기획자, 예술·공연 기획자",
    },
    "사회공헌형": {
        "desc": "일의 의미와 사회적 가치를 중시하며 타인에게 도움이 되길 원하는 유형입니다.",
        "strength": "공감능력, 윤리의식, 협력",
        "caution": "자신의 보상과 에너지 관리도 챙겨야 합니다.",
        "jobs": "ESG 담당, 사회적기업, 교육·상담, NGO, 공공정책",
        "ai_skills": ["공감과 신뢰에 기반한 대인 서비스 능력",
                      "AI 윤리·편향·개인정보 이슈에 대한 감수성",
                      "AI를 활용한 사회문제 해결 기획력"],
        "safe_jobs": "심리상담사, 사회복지사, 교육·멘토링 전문가, AI 윤리·ESG 정책 담당",
    },
}

# (구분, 문항, 역채점 여부)
QUESTIONS = [
    ("모험가형", "나는 아직 검증되지 않은 새로운 일에 도전하는 것이 설렌다.", False),
    ("모험가형", "실패 위험이 있더라도 큰 성과가 가능하다면 도전하겠다.", False),
    ("모험가형", "해외 근무나 낯선 환경에서 일하는 것이 기대된다.", False),
    ("모험가형", "나는 직접 창업해 보고 싶은 생각이 있다.", False),
    ("안정추구형", "연봉이 높더라도 고용이 불안정한 직장은 피하고 싶다.", False),
    ("안정추구형", "정년까지 안정적으로 일할 수 있는 직장이 좋다.", False),
    ("안정추구형", "일과 개인 생활의 균형(워라밸)이 진로 선택에서 매우 중요하다.", False),
    ("안정추구형", "명확한 규칙과 절차가 있는 업무 환경이 편하다.", False),
    ("전문가형", "한 분야의 최고 전문가가 되는 것이 나의 목표이다.", False),
    ("전문가형", "새로운 지식과 기술을 깊이 공부하는 것이 즐겁다.", False),
    ("전문가형", "직급보다 전문성으로 인정받고 싶다.", False),
    ("전문가형", "복잡한 문제를 끝까지 분석하고 해결하는 일이 좋다.", False),
    ("리더형", "팀을 이끌고 목표를 달성하는 경험이 보람 있다.", False),
    ("리더형", "중요한 결정을 내리는 역할을 맡고 싶다.", False),
    ("리더형", "다른 사람을 설득하고 영향을 주는 일에 자신 있다.", False),
    ("리더형", "나는 조직에서 승진하여 높은 직위에 오르고 싶다.", False),
    ("창의가형", "정해진 방식보다 나만의 아이디어로 일하는 것이 좋다.", False),
    ("창의가형", "새로운 콘텐츠나 서비스를 기획하는 일에 흥미가 있다.", False),
    ("창의가형", "자율성과 자유로운 분위기가 보장되는 직장을 원한다.", False),
    ("창의가형", "반복적인 업무보다 매번 새로운 일을 하는 편이 좋다.", False),
    ("사회공헌형", "내 일이 사회에 긍정적인 영향을 주길 바란다.", False),
    ("사회공헌형", "보수가 적더라도 의미 있는 일이라면 선택할 수 있다.", False),
    ("사회공헌형", "다른 사람을 돕거나 가르치는 일에서 보람을 느낀다.", False),
    ("사회공헌형", "기업의 윤리와 사회적 책임(ESG)을 중요하게 생각한다.", False),
    ("AI", "나는 ChatGPT 같은 AI 도구를 학업·업무에 적극적으로 활용한다.", False),
    ("AI", "나는 AI가 만든 결과물을 그대로 쓰지 않고 사실 여부와 품질을 검증한다.", False),
    ("AI", "나는 정해진 매뉴얼대로만 일하는 것이 편하고, 새로운 방식을 배우는 것은 부담스럽다.", True),
    ("AI", "나는 공감, 협상, 갈등 조정처럼 사람 사이의 문제를 푸는 데 강점이 있다.", False),
    ("AI", "나는 정답이 없는 문제에서 스스로 문제를 정의하고 판단을 내리는 편이다.", False),
    ("AI", "내가 희망하는 업무는 대부분 정해진 정보를 정리·반복 처리하는 일이다.", True),
]
N = len(QUESTIONS)
CAREER_TYPES = list(TYPES.keys())

# ============================================================
# 상태 / 콜백
# ============================================================
st.session_state.setdefault("auth", False)
st.session_state.setdefault("idx", 0)
st.session_state.setdefault("answers", [])
st.session_state.setdefault("order", random.sample(range(N), N))


def answer(label):
    st.session_state.answers.append(label)
    st.session_state.idx += 1


def undo():
    if st.session_state.answers:
        st.session_state.answers.pop()
        st.session_state.idx -= 1


def restart():
    st.session_state.idx = 0
    st.session_state.answers = []
    st.session_state.order = random.sample(range(N), N)


def ai_grade(score):
    if score >= 75:
        return ("🟢 AI 협업형 인재", "대체 가능성 낮음", "#16A34A",
                "AI를 도구로 활용하면서 사람 고유의 판단력과 관계 역량도 갖춘 상태입니다. "
                "지금의 강점을 전문 분야와 연결해 더 키워 보세요.")
    if score >= 50:
        return ("🟡 보완 필요형 인재", "대체 가능성 중간", "#D97706",
                "AI 활용 경험이나 고유 역량 중 일부가 부족합니다. "
                "AI 도구를 매일 써 보고, 결과를 검증하는 습관을 들이면 경쟁력이 크게 올라갑니다.")
    return ("🔴 대체 위험형 인재", "대체 가능성 높음", "#DC2626",
            "반복적·정형적 업무 중심의 역량은 AI로 대체되기 쉽습니다. "
            "AI 활용법을 익히고, 문제 정의·소통·판단 같은 사람 고유의 역량을 의도적으로 키우세요.")


def progress_html(i):
    pct_done = round(i / N * 100)
    return (f'<div class="pbar"><div style="width:{pct_done}%"></div></div>'
            f'<div class="pcap">{i} / {N} 완료 · {pct_done}%</div>')


# ============================================================
# 로그인 화면
# ============================================================
if not st.session_state.auth:
    html('<div class="hero"><div class="big-bg">AI</div>'
         '<span class="chip dark">AI CAREER TYPE TEST</span>'
         '<h1>AI 시대,<br>나의 진로 유형은?</h1>'
         '<p>30개의 질문으로 알아보는 나의 진로 유형과 AI 경쟁력</p></div>')
    html('<div class="features">'
         '<div class="feature"><div class="ic">🧭</div><b>6가지 유형</b><span>진로 성향 분석</span></div>'
         '<div class="feature"><div class="ic">💬</div><b>챗봇 대화</b><span>5점 척도 응답</span></div>'
         '<div class="feature"><div class="ic">🤖</div><b>AI 역량 진단</b><span>대체 가능성 평가</span></div>'
         '<div class="feature"><div class="ic">📄</div><b>결과지 제공</b><span>추천 직무 · 다운로드</span></div>'
         '</div>')
    pw = st.text_input("비밀번호", type="password", placeholder="비밀번호를 입력하세요",
                       label_visibility="collapsed")
    if st.button("검사 시작하기  →", type="primary", use_container_width=True):
        if pw == PASSWORD:
            st.session_state.auth = True
            st.rerun()
        else:
            st.error("비밀번호가 올바르지 않습니다.")
    st.stop()

# ============================================================
# 검사 진행 화면
# ============================================================
if st.session_state.idx < N:
    i = st.session_state.idx
    q = QUESTIONS[st.session_state.order[i]]

    html('<span class="chip">AI 시대 진로 유형 검사</span>')
    html(progress_html(i))

    if i == 0:
        with st.chat_message("assistant", avatar="🧭"):
            st.write(f"안녕하세요! 진로와 AI 시대 역량에 대한 {N}개의 문장을 보여드릴게요. "
                     "각 문장에 얼마나 동의하는지 선택해 주세요.")

    if i > 0:
        with st.expander(f"지난 대화 보기 ({i}개 응답)"):
            for k, label in enumerate(st.session_state.answers):
                pq = QUESTIONS[st.session_state.order[k]]
                with st.chat_message("assistant", avatar="🧭"):
                    st.write(f"**Q{k+1}.** {pq[1]}")
                with st.chat_message("user"):
                    st.write(label)

    html(f'<div class="qcard"><span class="chip">Q{i+1} / {N}</span>'
         f'<p class="qtext">{q[1]}</p></div>')

    cols = st.columns(5)
    for c, label in zip(cols, SCALE):
        c.button(label, key=f"b{i}_{label}", on_click=answer,
                 args=(label,), use_container_width=True)
    if i > 0:
        st.button("← 이전 문항으로", on_click=undo)

# ============================================================
# 결과지
# ============================================================
else:
    type_score = {t: 0 for t in CAREER_TYPES}
    ai_raw = 0
    for pos, label in enumerate(st.session_state.answers):
        cat, _, rev = QUESTIONS[st.session_state.order[pos]]
        v = SCALE[label]
        if rev:
            v = 6 - v
        if cat == "AI":
            ai_raw += v
        else:
            type_score[cat] += v

    n_ai = sum(1 for q in QUESTIONS if q[0] == "AI")
    per_type = (N - n_ai) // len(CAREER_TYPES)
    pct = {t: round(s / (per_type * 5) * 100) for t, s in type_score.items()}
    ranked = sorted(pct.items(), key=lambda x: x[1], reverse=True)
    top, sub = ranked[0][0], ranked[1][0]
    info = TYPES[top]
    ai_score = round(ai_raw / (n_ai * 5) * 100)
    grade, risk, color, advice = ai_grade(ai_score)

    # 1) 결과 히어로
    html(f'<div class="result-hero"><span class="chip dark">나의 진로 유형</span>'
         f'<h2>{ICONS[top]} {top}</h2><p>{info["desc"]}</p>'
         f'<span class="chip dark">보조 유형 · {ICONS[sub]} {sub} {pct[sub]}점</span></div>')

    # 2) 유형별 점수
    bars = ""
    for t, p in ranked:
        cls = "bar-fill top" if t == top else "bar-fill"
        bars += (f'<div class="bar-row"><div class="bar-label">{ICONS[t]} {t}</div>'
                 f'<div class="bar-track"><div class="{cls}" style="width:{p}%"></div></div>'
                 f'<div class="bar-val">{p}</div></div>')
    html(f'<div class="card"><h4>유형별 점수 (100점 만점)</h4>{bars}</div>')

    # 3) 강점 / 유의점 / 추천 직무
    html('<div class="sec-title">나의 유형 한눈에 보기</div>')
    c1, c2, c3 = st.columns(3)
    c1.markdown(f'<div class="card"><h4>💪 강점</h4><p>{info["strength"]}</p></div>',
                unsafe_allow_html=True)
    c2.markdown(f'<div class="card"><h4>⚠️ 유의점</h4><p>{info["caution"]}</p></div>',
                unsafe_allow_html=True)
    c3.markdown(f'<div class="card"><h4>💼 일반 추천 직무</h4><p>{info["jobs"]}</p></div>',
                unsafe_allow_html=True)

    # 4) AI 시대 핵심 역량 (네이비 섹션)
    skills = "".join(f'<div class="skill"><div class="no">SKILL 0{n+1}</div><p>{s}</p></div>'
                     for n, s in enumerate(info["ai_skills"]))
    html(f'<div class="navy"><span class="chip dark">AI ERA</span>'
         f'<h3>🤖 AI 시대, {top}에게 필요한 핵심 역량</h3>'
         f'<div class="skills">{skills}</div></div>')

    # 5) AI 대체 불가 직무
    job_chips = "".join(f'<span class="chip line">{j.strip()}</span>'
                        for j in info["safe_jobs"].split(","))
    html(f'<div class="card"><h4>🛡️ AI로 대체되기 어려운 추천 직무</h4>{job_chips}</div>')

    # 6) AI 대체 가능성 진단
    html(f'<div class="card"><h4>📊 나의 AI 대체 가능성 진단</h4><div class="diag">'
         f'<div class="ring" style="background:conic-gradient({color} {ai_score*3.6}deg,#E4EDFF 0deg)">'
         f'<div class="ring-in"><b>{ai_score}</b><span>/ 100점</span></div></div>'
         f'<div><span class="grade" style="background:{color}">{grade}</span>'
         f'<p><b>{risk}</b></p><p style="margin-top:8px">{advice}</p></div></div></div>')
    st.caption("※ 자기보고식 약식 검사로 참고용이며, 전문 심리검사를 대체하지 않습니다.")

    # 7) 다운로드 / 다시 하기
    report = (f"[AI 시대 진로 유형 검사 결과] {datetime.now():%Y-%m-%d}\n"
              f"주 유형: {top}\n보조 유형: {sub}\n\n"
              + "\n".join(f"{t}: {p}점" for t, p in ranked)
              + f"\n\n강점: {info['strength']}\n유의점: {info['caution']}\n"
              f"일반 추천 직무: {info['jobs']}\n\n"
              f"[AI 시대 핵심 역량]\n" + "\n".join(f"- {s}" for s in info["ai_skills"])
              + f"\n\n[AI 대체 불가 추천 직무]\n{info['safe_jobs']}\n\n"
              f"[AI 대체 가능성 진단]\nAI 경쟁력 점수: {ai_score}점 ({risk})\n"
              f"{grade}\n{advice}")
    b1, b2 = st.columns(2)
    b1.download_button("📥 결과지 다운로드 (.txt)", report, file_name="career_result.txt",
                       use_container_width=True)
    b2.button("🔄 다시 검사하기", on_click=restart, type="primary", use_container_width=True)
