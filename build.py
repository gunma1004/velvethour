import os
import json
from urllib.parse import quote
from datetime import datetime

SITE_NAME = "벨벳아워"
DOMAIN = "https://velvethour.netlify.app"
OUTPUT_DIR = "dist"
THEME_COLOR = "#23718B"
ACCENT_COLOR = "#195266"

SHOPS = [
    {"id": 1, "name": "퀸즈홈테라피", "phone": "0507-1280-3296", "course": "스웨디시", "spot": "24시간 방문 안내", "note": "차분한 응대와 정돈된 방문 동선으로 안내해 드립니다."},
    {"id": 2, "name": "한국미인테라피", "phone": "0507-1280-3140", "course": "아로마", "spot": "신속 상담 연결", "note": "편안한 향과 세심한 케어 중심으로 연결해 드립니다."},
    {"id": 3, "name": "오늘밤테라피", "phone": "0507-1280-3199", "course": "홈타이", "spot": "야간·새벽 대응", "note": "늦은 시간에도 계신 자리 기준으로 차근히 안내합니다."},
    {"id": 4, "name": "주주테라피", "phone": "0507-1280-3197", "course": "스웨디시", "spot": "맞춤 휴식 안내", "note": "몸의 피로도와 컨디션을 살핀 뒤 코스를 조율합니다."},
    {"id": 5, "name": "기쁨테라피", "phone": "0507-1280-3183", "course": "건식·경락", "spot": "정찰제 안내", "note": "불필요한 추가 안내 없이 이용 절차를 알기 쉽게 전합니다."},
    {"id": 6, "name": "미인클럽테라피", "phone": "0507-1280-3180", "course": "로미로미", "spot": "1:1 방문 케어", "note": "자택과 숙소 등 실내 공간에 맞춰 조용히 진행합니다."},
]

REGIONS = {
    "서울": [
        "강남구", "서초구", "송파구", "강동구", "영등포구", "마포구",
        "용산구", "종로구", "중구", "동대문구", "광진구", "성동구",
        "동작구", "관악구", "강서구", "양천구", "구로구", "은평구", "노원구"
    ],
    "경기": [
        "수원시 영통구", "수원시 팔달구", "성남시 분당구", "용인시 수지구",
        "화성시", "안양시 동안구", "부천시", "안산시 단원구", "안산시 상록구",
        "김포시", "광명시", "구리시", "남양주시", "광주시", "동두천시", "안성시", "고양시 일산동구"
    ],
    "인천": [
        "남동구", "부평구", "미추홀구", "연수구", "서구", "계양구", "중구", "옹진군"
    ]
}

COURSES = [
    {
        "slug": "home",
        "name": "홈타이",
        "price": "120000",
        "short": "실내 방문형 타이 관리",
        "desc": "외출이 번거로운 날 집이나 숙소에서 바로 받을 수 있는 코스입니다. 계신 동·호수 또는 출입 안내를 미리 전해 주시면 동선이 매끄러워집니다.",
        "tip": "주차 여부나 공동현관 출입 방법을 함께 알려 주시면 도착 안내가 수월합니다."
    },
    {
        "slug": "swedish",
        "name": "스웨디시",
        "price": "150000",
        "short": "부드러운 오일 리듬 관리",
        "desc": "오일을 활용해 몸의 결을 따라 천천히 풀어 주는 방식입니다. 강한 지압보다 잔잔한 호흡과 리듬을 원하실 때 선택하기 좋습니다.",
        "tip": "목·어깨·등처럼 유독 뭉친 부위를 미리 말씀해 주시면 집중 흐름을 잡기 쉽습니다."
    },
    {
        "slug": "aroma",
        "name": "아로마",
        "price": "150000",
        "short": "향 선택 중심의 이완 관리",
        "desc": "아로마 오일의 향과 분위기를 더해 긴장을 가라앉히는 데 초점을 맞춘 코스입니다. 하루 일과를 마친 뒤 차분히 쉬고 싶을 때 어울립니다.",
        "tip": "선호하는 향이나 피하고 싶은 향이 있다면 상담 시 편하게 말씀해 주세요."
    },
    {
        "slug": "thai",
        "name": "타이",
        "price": "120000",
        "short": "스트레칭·관절 이완 관리",
        "desc": "편안한 복장 위에서 관절과 근육을 늘려 주고 굳은 몸을 가볍게 펴 주는 코스입니다. 장시간 앉아 있거나 서 있어 뻐근할 때 적합합니다.",
        "tip": "허리·골반·종아리 등 뻣뻣함이 느껴지는 부위를 먼저 짚어 주시면 좋습니다."
    },
]

FAQS = [
    ("지역을 먼저 말씀드리면 무엇이 달라지나요?", "계신 시·군·구와 주변 기준점을 먼저 알려 주시면 이동 동선과 연결 가능 여부를 더 정확하게 안내해 드릴 수 있습니다."),
    ("코스 금액 외에 별도 비용이 생기나요?", "60분 120,000원, 90분 150,000원, 120분 180,000원 기준으로 안내하며 임의로 추가 비용을 덧붙이지 않습니다."),
    ("제휴 상담은 어떻게 연결되나요?", "안내된 0507 번호를 선택하시면 해당 제휴 상담 창구로 이어지며, 희망 시간과 지역을 말씀하시면 됩니다."),
    ("방문 전 미리 준비할 것이 있나요?", "조용히 휴식할 수 있는 공간과 정확한 위치 정보만 갖추어 두시면 차분히 안내받으실 수 있습니다.")
]

CSS_CONTENT = f"""
:root {{
  --brand: {THEME_COLOR};
  --brand-dark: {ACCENT_COLOR};
  --bg: #F4F7F9;
  --surface: #FFFFFF;
  --ink: #182228;
  --muted: #5A6B75;
  --line: #DCE4EA;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.7;
  word-break: keep-all;
}}
a {{ color: inherit; text-decoration: none; }}
.wrap {{ max-width: 1120px; margin: 0 auto; padding: 0 20px; }}
.util {{ background: #EBF0F4; border-bottom: 1px solid var(--line); font-size: 0.84rem; color: var(--muted); }}
.util-in {{ display: flex; justify-content: space-between; align-items: center; min-height: 36px; gap: 12px; flex-wrap: wrap; }}
.util-nav {{ display: flex; gap: 14px; }}
.util-nav a:hover {{ color: var(--brand); }}
.hd {{ background: var(--surface); border-bottom: 1px solid var(--line); position: sticky; top: 0; z-index: 50; }}
.hd-row {{ display: flex; align-items: center; justify-content: space-between; min-height: 68px; gap: 18px; flex-wrap: wrap; }}
.brand {{ font-size: 1.35rem; font-weight: 800; color: var(--brand); letter-spacing: -0.02em; }}
.gnb {{ display: flex; gap: 18px; font-weight: 600; font-size: 0.95rem; }}
.gnb a:hover {{ color: var(--brand); }}
.hd-quick {{ display: flex; gap: 8px; flex-wrap: wrap; }}
.hd-quick a {{ font-size: 0.82rem; padding: 5px 10px; border-radius: 999px; background: var(--bg); border: 1px solid var(--line); color: var(--muted); }}
.hd-quick a:hover {{ border-color: var(--brand); color: var(--brand); }}
.hero {{ background: linear-gradient(135deg, #16485A 0%, var(--brand) 100%); color: #fff; padding: 58px 0 52px; }}
.step {{ font-size: 0.9rem; opacity: 0.88; margin-bottom: 10px; }}
.hero h1 {{ font-size: clamp(1.7rem, 3.8vw, 2.45rem); font-weight: 800; line-height: 1.32; margin-bottom: 14px; }}
.hero h1 b {{ color: #CBEAF5; font-weight: 800; }}
.hero p {{ max-width: 680px; font-size: 1rem; opacity: 0.94; }}
.crumb {{ padding: 14px 0 0; font-size: 0.86rem; color: var(--muted); }}
.crumb a {{ text-decoration: underline; }}
.sec {{ padding: 44px 0; }}
.sec-hd {{ margin-bottom: 20px; }}
.sec-hd h2 {{ display: flex; align-items: center; gap: 10px; font-size: 1.38rem; font-weight: 800; margin-bottom: 4px; }}
.sec-hd h2 i {{ font-style: normal; font-size: 0.88rem; font-weight: 800; color: var(--brand); background: #E3F0F5; padding: 2px 8px; border-radius: 6px; }}
.sec-hd p {{ color: var(--muted); font-size: 0.94rem; }}
.panel {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 22px; }}
.gu-list {{ list-style: none; display: flex; flex-wrap: wrap; gap: 8px; }}
.gu-list a {{ display: inline-flex; align-items: center; gap: 6px; padding: 7px 13px; border-radius: 8px; background: var(--bg); border: 1px solid var(--line); font-size: 0.9rem; font-weight: 600; }}
.gu-list a em {{ font-style: normal; font-size: 0.76rem; color: var(--muted); }}
.gu-list a:hover {{ border-color: var(--brand); color: var(--brand); background: #EFF7FA; }}
.course-list {{ list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 14px; }}
.course-card {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 20px; display: flex; flex-direction: column; justify-content: space-between; gap: 12px; }}
.course-card b {{ font-size: 1.15rem; display: block; margin-bottom: 2px; }}
.course-sub {{ font-size: 0.84rem; color: var(--muted); margin-bottom: 6px; }}
.course-meta {{ font-size: 0.92rem; font-weight: 700; color: var(--brand); margin-bottom: 8px; }}
.course-card span {{ font-size: 0.92rem; color: var(--muted); display: block; }}
.course-link {{ font-size: 0.88rem; font-weight: 700; color: var(--brand); }}
.spot-list {{ list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px; }}
.spot-card {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 20px; display: flex; flex-direction: column; justify-content: space-between; gap: 12px; }}
.spot-area {{ font-size: 0.82rem; font-weight: 700; color: var(--brand); }}
.spot-name {{ font-size: 1.2rem; font-weight: 800; margin: 4px 0 6px; }}
.spot-tags {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 8px; }}
.spot-tags i {{ font-style: normal; font-size: 0.78rem; background: var(--bg); border: 1px solid var(--line); padding: 2px 8px; border-radius: 6px; color: var(--muted); }}
.spot-note {{ font-size: 0.9rem; color: var(--muted); }}
.call-btn {{ display: block; text-align: center; background: var(--brand); color: #fff; font-weight: 700; padding: 11px 14px; border-radius: 9px; font-size: 0.96rem; }}
.call-btn:hover {{ background: var(--brand-dark); }}
.tag-list {{ list-style: none; display: flex; flex-wrap: wrap; gap: 8px; }}
.tag-list a {{ display: inline-block; padding: 6px 12px; border-radius: 999px; background: var(--bg); border: 1px solid var(--line); font-size: 0.86rem; color: var(--ink); }}
.tag-list a:hover {{ border-color: var(--brand); color: var(--brand); }}
.idx-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 22px; }}
.idx-col h3 {{ font-size: 1.08rem; font-weight: 800; margin-bottom: 10px; color: var(--brand); }}
.idx-col ul {{ list-style: none; display: flex; flex-wrap: wrap; gap: 7px; }}
.idx-col li a {{ display: inline-block; padding: 5px 10px; border-radius: 7px; background: var(--bg); border: 1px solid var(--line); font-size: 0.86rem; }}
.faq-wrap {{ display: flex; flex-direction: column; gap: 10px; }}
.faq-card {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 18px 20px; }}
.faq-card h3 {{ font-size: 1rem; font-weight: 700; margin-bottom: 5px; }}
.faq-card p {{ font-size: 0.92rem; color: var(--muted); }}
.ft {{ background: #152127; color: #B4C3CC; padding: 36px 0; font-size: 0.88rem; margin-top: 24px; }}
.ft strong {{ color: #fff; }}
"""


def encode_path(segs):
    if not segs:
        return "/"
    return "/" + "/".join(quote(s) for s in segs) + "/"


def get_sido_profile(sido):
    profiles = {
        "서울": {
            "desc": "도심 업무지구와 주거지가 밀집한 서울 각 구별 케어 안내와 상담 정보를 정리했습니다.",
            "h1_sub": "서울 권역별 이동 여건과 휴식 코스를 차근히 정리했습니다",
            "intro": "출퇴근 동선이 촘촘한 서울에서는 계신 구와 인접 역·거점을 먼저 짚어 주시면 이동과 시간 조율이 한결 수월합니다."
        },
        "경기": {
            "desc": "신도시와 원도심, 생활권이 넓게 이어진 경기 시·군·구별 케어 안내입니다.",
            "h1_sub": "경기 시·군·구 생활권에 맞춰 안내를 나누어 두었습니다",
            "intro": "권역별 거리가 넓은 경기 지역은 시·군·구 단위를 먼저 지정해 주셔야 방문 가능 여부와 소요 시간을 빠르게 확인할 수 있습니다."
        },
        "인천": {
            "desc": "도심 주거지와 항만·공항 생활권이 공존하는 인천 구·군별 케어 안내입니다.",
            "h1_sub": "인천 주요 구·군 기준으로 상담 동선을 정리했습니다",
            "intro": "생활권마다 이동 흐름이 다른 인천에서는 구·군 이름을 먼저 알려 주시면 계신 곳 근처 중심으로 안내하기 좋습니다."
        }
    }
    return profiles[sido]


def get_gu_profile(sido, gu):
    custom_profiles = {
        ("서울", "강남구"): (
            f"강남구 업무·체류 동선별 휴식 안내 | {SITE_NAME}",
            "강남구 테헤란로·역세권 및 숙박·도심 체류 환경에 맞춘 코스별 출장마사지 안내와 상담 연결 정보입니다.",
            "<b>강남구 기준 안내</b><br>도심 이동과 체류 시간대에 맞춘 안내",
            "강남구는 업무·상업·숙박 공간이 촘촘하게 모여 있어 시간대별 이동 여건을 함께 보는 것이 좋습니다. 계신 곳의 인접 역이나 블록, 원하시는 시간대를 먼저 말씀해 주세요."
        ),
        ("서울", "강서구"): (
            f"강서구 마곡·주거 권역 휴식 안내 | {SITE_NAME}",
            "강서구 마곡·발산 일대와 주거·공항 인접 생활권에서 활용할 수 있는 출장마사지 안내입니다.",
            "<b>강서구 자리를 살폈습니다</b><br>업무지구와 주거 단지가 어우러진 강서 생활권 안내",
            "강서구는 마곡·발산 업무·출장 동선과 주거 단지가 함께 자리합니다. 계신 곳이 직장·숙소·자택 중 어디인지와 희망 시각을 먼저 짚어 주시면 안내가 수월합니다."
        ),
        ("경기", "수원시 영통구"): (
            f"수원시 영통구 생활권별 케어 안내 | {SITE_NAME}",
            "수원시 영통구 주거·연구·상권 밀집 지역의 코스 특징과 출장마사지 상담 연결 안내입니다.",
            "<b>수원시 영통구 안내</b><br>영통 생활권 동선에 맞춘 휴식 코스 정보",
            "영통구는 아파트 단지와 상권·역세권이 고르게 이어지는 곳입니다. 인접 역이나 큰 길, 원하시는 코스를 먼저 알려 주시면 확인이 빠릅니다."
        ),
        ("경기", "수원시 팔달구"): (
            f"수원시 팔달구 도심·주거권 케어 안내 | {SITE_NAME}",
            "수원시 팔달구 수원역·도심 및 주거 인접 구역 기준 출장마사지 코스 안내입니다.",
            "<b>수원시 팔달구 안내</b><br>도심·역세권 및 인근 주거지 기준 안내",
            "팔달구는 역세권과 도심·주거지가 맞닿아 있어 위치 기준점을 명확히 짚는 것이 좋습니다. 계신 주변과 희망 시간대를 먼저 말씀해 주세요."
        ),
        ("경기", "김포시"): (
            f"김포시 신도시·권역별 케어 안내 | {SITE_NAME}",
            "김포시 한강신도시 및 주요 생활권별 이동 여건과 출장마사지 안내입니다.",
            "<b>김포시 지역 안내</b><br>신도시·도심 권역 거리를 고려한 안내",
            "김포는 신도시 권역과 구도심·외곽 간 거리가 제법 벌어지는 곳들이 있습니다. 계신 동네나 신도시 권역을 먼저 짚어 주시면 연결 가능 여부를 빠르게 살필 수 있습니다."
        ),
        ("경기", "고양시 일산동구"): (
            f"고양시 일산동구 생활권 케어 안내 | {SITE_NAME}",
            "고양시 일산동구 역세권·주거 단지 중심 코스별 특징과 출장마사지 상담 안내입니다.",
            "<b>고양시 일산동구 안내</b><br>일산동구 주요 역·단지 기준 코스 안내",
            "일산동구는 역세권과 주거 단지가 함께 형성되어 있어 기준이 되는 역이나 사거리를 먼저 말씀해 주시면 동선을 잡기 좋습니다."
        ),
        ("인천", "남동구"): (
            f"인천 남동구 생활권·도심 케어 안내 | {SITE_NAME}",
            "인천 남동구 주거 밀집 지역과 주요 거점 기준 케어 안내입니다.",
            "<b>인천 남동구 안내</b><br>남동구 주거·생활권 기준 코스 정보",
            "남동구는 주거 단지와 주요 생활 거점이 넓게 이어져 있습니다. 계신 구역과 원하시는 시간대를 먼저 전해 주시면 차근히 안내해 드립니다."
        ),
        ("경기", "안산시 단원구"): (
            f"안산시 단원구 권역별 케어 안내 | {SITE_NAME}",
            "안산시 단원구 주거·상권 및 인접 구역 기준 출장마사지 코스 안내입니다.",
            "<b>안산시 단원구 안내</b><br>단원구 생활권 동선에 맞춘 안내",
            "단원구는 주거·상권 권역과 산업·외곽 인접 구역의 특성이 다릅니다. 계신 주변 기준점과 희망 코스를 말씀해 주시면 연결 흐름을 잡기 쉽습니다."
        ),
        ("경기", "안산시 상록구"): (
            f"안산시 상록구 생활권 케어 안내 | {SITE_NAME}",
            "안산시 상록구 주거·역세권 중심 코스 안내와 출장마사지 상담 정보입니다.",
            "<b>안산시 상록구 안내</b><br>상록구 주거·역세권 기준 코스 정보",
            "상록구는 주거 단지와 역세권이 이어지는 편이라 가까운 역이나 주요 도로를 기준으로 위치를 알려 주시면 안내가 한결 매끄럽습니다."
        ),
        ("경기", "평택시"): (
            f"평택시 권역별 케어 안내 | {SITE_NAME}",
            "평택시 도심·신도시·남부 생활권별 이동 거리를 고려한 코스 안내입니다.",
            "<b>평택시 지역 안내</b><br>권역 간 이동 거리를 감안한 상담 안내",
            "평택은 생활권 간 이동 거리가 긴 편이어서 계신 읍·면·동이나 주요 거점을 먼저 짚어 주시는 것이 좋습니다. 원하시는 시간대와 함께 전해 주세요."
        ),
    }
    if (sido, gu) in custom_profiles:
        return custom_profiles[(sido, gu)]

    biz_hubs = {"서초구", "영등포구", "마포구", "용산구", "종로구", "중구", "성동구", "성남시 분당구", "안양시 동안구"}
    res_hubs = {"송파구", "강동구", "양천구", "노원구", "은평구", "동작구", "관악구", "구로구", "광진구", "동대문구", "용인시 수지구", "화성시", "부천시", "광명시", "부평구", "연수구", "계양구"}

    if gu in biz_hubs:
        return (
            f"{sido} {gu} 업무·역세권 체류 케어 안내 | {SITE_NAME}",
            f"{sido} {gu} 업무 및 이동 중 활용할 수 있는 코스별 특징과 상담 안내입니다.",
            f"<b>{gu} 기준 안내</b><br>{sido} {gu} 이동 동선에 맞춘 코스 정보",
            f"{sido} {gu}는 업무 이동과 외부 일정이 잦은 편이라, 도착 희망 시간과 계신 위치를 먼저 알려 주시면 안내가 깔끔해집니다."
        )
    if gu in res_hubs:
        return (
            f"{sido} {gu} 주거·생활권 케어 안내 | {SITE_NAME}",
            f"{sido} {gu} 주거 단지 및 생활권에서 휴식할 수 있도록 정리한 코스 안내입니다.",
            f"<b>{gu} 자리를 살폈습니다</b><br>{sido} {gu} 생활권 기준 코스 안내",
            f"{sido} {gu}는 주거 생활권 비중이 높아 퇴근 후나 휴식 시간에 실내에서 편하게 쉬실 수 있는 안내를 중심으로 살펴보시기 좋습니다."
        )
    return (
        f"{sido} {gu} 지역별 케어·상담 안내 | {SITE_NAME}",
        f"{sido} {gu} 계신 곳을 기준으로 코스 특징과 상담 연결 정보를 정리한 페이지입니다.",
        f"<b>{gu} 지역 안내</b><br>{sido} {gu} 인근 기준 코스 및 연결 정보",
        f"{sido} {gu} 내 세부 위치와 원하시는 코스를 말씀해 주시면 상황에 맞는 연결 흐름을 안내해 드립니다."
    )


def build_json_ld(page_url, page_title, page_desc, area_name="서울·경기·인천", breadcrumbs=None):
    schemas = [
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": page_title,
            "description": page_desc,
            "url": page_url,
            "inLanguage": "ko",
            "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": DOMAIN}
        },
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebSite",
                    "name": SITE_NAME,
                    "url": DOMAIN,
                    "inLanguage": "ko",
                    "description": page_desc
                },
                {
                    "@type": "Organization",
                    "name": SITE_NAME,
                    "url": DOMAIN,
                    "logo": f"{DOMAIN}/assets/bi/og.png",
                    "telephone": SHOPS[0]["phone"],
                    "areaServed": area_name
                }
            ]
        },
        {
            "@context": "https://schema.org",
            "@type": "HealthAndBeautyBusiness",
            "name": f"{SITE_NAME} ({area_name})",
            "url": page_url,
            "telephone": SHOPS[0]["phone"],
            "priceRange": "120000-180000",
            "image": f"{DOMAIN}/assets/bi/og.png",
            "address": {
                "@type": "PostalAddress",
                "addressCountry": "KR",
                "addressRegion": area_name
            },
            "areaServed": area_name,
            "openingHours": "Mo-Su 00:00-24:00",
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "코스 안내",
                "itemListElement": [
                    {
                        "@type": "Offer",
                        "name": c["name"],
                        "price": c["price"],
                        "priceCurrency": "KRW"
                    } for c in COURSES
                ]
            }
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": f"{area_name} 제휴 안내 목록",
            "numberOfItems": len(SHOPS),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "item": {
                        "@type": "HealthAndBeautyBusiness",
                        "name": s["name"],
                        "telephone": s["phone"],
                        "areaServed": area_name,
                        "priceRange": "120000-180000",
                        "url": page_url
                    }
                } for i, s in enumerate(SHOPS)
            ]
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}
                } for q, a in FAQS
            ]
        }
    ]
    if breadcrumbs:
        schemas.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": name,
                    "item": url
                } for idx, (name, url) in enumerate(breadcrumbs)
            ]
        })
    return "\n".join(
        f'<script type="application/ld+json">{json.dumps(sc, ensure_ascii=False)}</script>'
        for sc in schemas
    )


def render_gu_chips(area_label):
    items = []
    for sido, gus in REGIONS.items():
        for gu in gus:
            label = f"{area_label} · {gu}" if area_label != "서울·경기·인천" and not area_label.endswith(gu) else gu
            items.append(f'<li><a href="{encode_path([sido, gu])}">{label}<em>{sido}</em></a></li>')
    return "\n".join(items[:18])


def render_course_cards():
    cards = []
    for c in COURSES:
        cards.append(f"""
        <li class="course-card">
          <div>
            <b>{c['name']}</b>
            <div class="course-sub">{c['short']}</div>
            <div class="course-meta">기준 {int(c['price']):,}원부터</div>
            <span>{c['desc']}</span>
          </div>
          <a class="course-link" href="{encode_path(['코스', c['name']])}">{c['name']} 상세 보기 →</a>
        </li>
        """)
    return "\n".join(cards)


def render_spot_cards(area_label):
    cards = []
    for s in SHOPS:
        tel_clean = s["phone"].replace("-", "")
        cards.append(f"""
        <li class="spot-card">
          <div>
            <div class="spot-area">{area_label}</div>
            <h3 class="spot-name">{s['name']}</h3>
            <div class="spot-tags"><i>{s['course']}</i><i>{s['spot']}</i></div>
            <p class="spot-note">{s['note']}</p>
          </div>
          <a class="call-btn" href="tel:{tel_clean}">📞 {s['phone']} 전화 연결</a>
        </li>
        """)
    return "\n".join(cards)


def render_combo_tags():
    sample_pairs = [
        ("서울", "강남구", "스웨디시"), ("서울", "서초구", "아로마"), ("서울", "송파구", "홈타이"),
        ("서울", "영등포구", "타이"), ("서울", "마포구", "스웨디시"), ("서울", "용산구", "아로마"),
        ("경기", "수원시 영통구", "스웨디시"), ("경기", "성남시 분당구", "아로마"), ("경기", "부천시", "홈타이"),
        ("경기", "용인시 수지구", "타이"), ("경기", "화성시", "스웨디시"), ("경기", "안양시 동안구", "아로마"),
        ("인천", "남동구", "홈타이"), ("인천", "부평구", "스웨디시"), ("인천", "연수구", "아로마"),
        ("인천", "서구", "타이"), ("인천", "미추홀구", "스웨디시"), ("인천", "계양구", "홈타이"),
    ]
    return "\n".join(f'<li><a href="{encode_path([sido, gu])}">{gu} {cname}</a></li>' for sido, gu, cname in sample_pairs)


def render_sido_index():
    cols = []
    for sido, gus in REGIONS.items():
        links = "".join(f'<li><a href="{encode_path([sido, gu])}">{gu}</a></li>' for gu in gus)
        cols.append(f"""
        <div class="idx-col">
          <h3><a href="{encode_path([sido])}">{sido} 전체 안내 →</a></h3>
          <ul>{links}</ul>
        </div>
        """)
    return "\n".join(cols)


def render_page(segs, title, desc, keywords, h1_html, sub_text, area_name="서울·경기·인천", breadcrumbs=None):
    url_path = encode_path(segs)
    canonical = f"{DOMAIN}{url_path}"
    ld_json = build_json_ld(canonical, title, desc, area_name, breadcrumbs)

    crumb_html = ""
    if breadcrumbs:
        parts = [
            f'<a href="{u}">{n}</a>' if i < len(breadcrumbs) - 1 else f'<span>{n}</span>'
            for i, (n, u) in enumerate(breadcrumbs)
        ]
        crumb_html = f'<div class="wrap"><nav class="crumb" aria-label="경로">{" &gt; ".join(parts)}</nav></div>'

    faq_html = "\n".join(
        f'<article class="faq-card"><h3>Q. {q}</h3><p>{a}</p></article>'
        for q, a in FAQS
    )

    html = f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="{THEME_COLOR}">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="keywords" content="{keywords}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta property="og:site_name" content="{SITE_NAME}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="ko_KR">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-dynamic-subset.min.css">
  <link rel="stylesheet" href="/style.css">
  {ld_json}
</head>
<body>
  <div class="util">
    <div class="wrap util-in">
      <span>지역·코스별 차분한 휴식 안내</span>
      <nav class="util-nav" aria-label="보조 메뉴">
        <a href="{encode_path(['지역별'])}">지역별</a>
        <a href="{encode_path(['업종별'])}">업종별</a>
        <a href="{encode_path(['매거진'])}">매거진</a>
        <a href="{encode_path(['공지사항'])}">공지사항</a>
      </nav>
    </div>
  </div>
  <header class="hd">
    <div class="wrap hd-row">
      <a class="brand" href="/">{SITE_NAME}</a>
      <nav class="gnb" aria-label="주요 메뉴">
        <a href="/">홈</a>
        <a href="{encode_path(['서울'])}">서울</a>
        <a href="{encode_path(['경기'])}">경기</a>
        <a href="{encode_path(['인천'])}">인천</a>
        <a href="{encode_path(['업종별'])}">코스안내</a>
      </nav>
      <div class="hd-quick">
        <a href="{encode_path(['서울', '강남구'])}">강남구</a>
        <a href="{encode_path(['경기', '성남시 분당구'])}">성남시 분당구</a>
        <a href="{encode_path(['경기', '수원시 영통구'])}">수원시 영통구</a>
        <a href="{encode_path(['인천', '남동구'])}">남동구</a>
      </div>
    </div>
  </header>
  <main>
    <section class="hero">
      <div class="wrap">
        <p class="step">지역·코스별 안내 · {area_name}</p>
        <h1>{h1_html}</h1>
        <p>{sub_text}</p>
      </div>
    </section>
    {crumb_html}
    <section class="sec">
      <div class="wrap">
        <div class="sec-hd">
          <h2><i>01</i>구 하나만 먼저 짚어 주십시오</h2>
          <p>계신 구나 시·군을 고르시면 통화가 한결 짧아집니다</p>
        </div>
        <div class="panel"><ul class="gu-list">{render_gu_chips(area_name)}</ul></div>
      </div>
    </section>
    <section class="sec">
      <div class="wrap">
        <div class="sec-hd">
          <h2><i>02</i>코스를 먼저 하나 골라 주십시오</h2>
          <p>손을 쓰는 방식과 어울리는 상황이 서로 다릅니다</p>
        </div>
        <ul class="course-list">{render_course_cards()}</ul>
      </div>
    </section>
    <section class="sec">
      <div class="wrap">
        <div class="sec-hd">
          <h2><i>03</i>오늘 앞에 모신 자리</h2>
          <p>{area_name} 기준 제휴 상담 연결 안내입니다</p>
        </div>
        <ul class="spot-list">{render_spot_cards(area_name)}</ul>
      </div>
    </section>
    <section class="sec">
      <div class="wrap">
        <div class="sec-hd">
          <h2><i>04</i>구와 코스가 마주치는 자리</h2>
          <p>자주 찾으시는 지역과 코스를 빠르게 이어 드립니다</p>
        </div>
        <div class="panel"><ul class="tag-list">{render_combo_tags()}</ul></div>
      </div>
    </section>
    <section class="sec">
      <div class="wrap">
        <div class="sec-hd">
          <h2><i>05</i>시·도를 차례대로 모셔 뒀습니다</h2>
          <p>시·도별 구·시·군 목록에서 원하시는 곳을 바로 여실 수 있습니다</p>
        </div>
        <div class="panel"><div class="idx-grid">{render_sido_index()}</div></div>
      </div>
    </section>
    <section class="sec">
      <div class="wrap">
        <div class="sec-hd">
          <h2>이용 전에 궁금하신 점</h2>
          <p>상담과 이용 전에 확인해 두시면 좋은 사항을 모았습니다</p>
        </div>
        <div class="faq-wrap">{faq_html}</div>
      </div>
    </section>
  </main>
  <footer class="ft">
    <div class="wrap">
      <p><strong>{SITE_NAME}</strong> · {DOMAIN}</p>
      <p style="margin-top:6px;">서울·경기·인천 지역별 코스 안내 및 제휴 연결 정보</p>
    </div>
  </footer>
</body>
</html>
"""
    out_dir = os.path.join(OUTPUT_DIR, *segs)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    return canonical


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS_CONTENT.strip())

    urls = [
        render_page(
            [],
            f"구마다 갈라 둔 지역·코스 안내 | {SITE_NAME}",
            "서울·경기·인천 각 지역의 특성과 코스별 특징을 나누어 정리한 안내 페이지입니다.",
            f"{SITE_NAME}, 스웨디시, 아로마, 홈타이, 타이",
            "<b>구 하나만 짚어 주십시오</b><br>원하시는 지역과 코스를 차근히 찾아보실 수 있습니다",
            "시·도나 구를 먼저 고르시면 이동 동선과 상담 연결이 수월해집니다. 코스별 손길 차이를 먼저 비교해 보셔도 좋습니다."
        ),
        render_page(
            ["지역별"],
            f"지역별 안내 목록 | {SITE_NAME}",
            "서울·경기·인천 세부 구·시·군 안내 페이지로 이동할 수 있는 디렉터리입니다.",
            f"{SITE_NAME}, 지역별 안내, 서울, 경기, 인천",
            "<b>지역별 안내를 모았습니다</b><br>구·시·군 단위로 나누어 살펴보세요",
            "계신 지역을 선택하시면 해당 권역의 특성과 상담 연결 정보를 확인하실 수 있습니다.",
            breadcrumbs=[("홈", f"{DOMAIN}/"), ("지역별", f"{DOMAIN}{encode_path(['지역별'])}")]
        ),
        render_page(
            ["업종별"],
            f"코스별 특징 비교 | {SITE_NAME}",
            "스웨디시·아로마·홈타이·타이 코스별 손길과 추천 상황을 비교해 보세요.",
            f"{SITE_NAME}, 코스 비교, 스웨디시, 아로마, 홈타이, 타이",
            "<b>코스를 먼저 골라 보십시오</b><br>휴식 목적에 맞는 손길을 찾아보세요",
            "원하시는 압의 강도와 향·스트레칭 여부 등에 따라 코스를 선택해 보실 수 있습니다.",
            breadcrumbs=[("홈", f"{DOMAIN}/"), ("업종별", f"{DOMAIN}{encode_path(['업종별'])}")]
        ),
        render_page(
            ["매거진"],
            f"이용 팁과 휴식 노트 | {SITE_NAME}",
            "상담 전 위치·시간을 전하는 요령과 휴식 준비에 도움이 되는 안내를 모았습니다.",
            f"{SITE_NAME}, 매거진, 이용 안내",
            "<b>차분히 읽어 두실 안내</b><br>상담을 한결 수월하게 이어 가는 요령",
            "원하는 시간대와 공간 조건을 미리 정리해 두면 통화 과정이 짧고 명확해집니다.",
            breadcrumbs=[("홈", f"{DOMAIN}/"), ("매거진", f"{DOMAIN}{encode_path(['매거진'])}")]
        ),
        render_page(
            ["공지사항"],
            f"공지 및 운영 기준 | {SITE_NAME}",
            f"{SITE_NAME} 안내 기준과 제휴 연결 원칙을 확인하실 수 있습니다.",
            f"{SITE_NAME}, 공지사항, 운영 기준",
            "<b>공지 및 운영 안내</b><br>{SITE_NAME} 기준을 전해 드립니다",
            "기준 요금 안내와 제휴 연결 방식을 투명하게 정리해 두고 있습니다.",
            breadcrumbs=[("홈", f"{DOMAIN}/"), ("공지사항", f"{DOMAIN}{encode_path(['공지사항'])}")]
        ),
    ]

    for c in COURSES:
        c_url = f"{DOMAIN}{encode_path(['코스', c['name']])}"
        urls.append(render_page(
            ["코스", c["name"]],
            f"{c['name']} ({c['short']}) | {SITE_NAME}",
            f"{c['desc']} {c['tip']}",
            f"{c['name']}, {c['short']}, {SITE_NAME}",
            f"<b>{c['name']} 안내</b><br>{c['short']} 중심으로 살펴보세요",
            f"{c['desc']} {c['tip']}",
            breadcrumbs=[("홈", f"{DOMAIN}/"), ("업종별", f"{DOMAIN}{encode_path(['업종별'])}"), (c["name"], c_url)]
        ))

    for sido, gus in REGIONS.items():
        prof = get_sido_profile(sido)
        sido_url = f"{DOMAIN}{encode_path([sido])}"
        urls.append(render_page(
            [sido],
            f"{sido} 지역·코스 안내 | {SITE_NAME}",
            prof["desc"],
            f"{sido} 안내, {sido} 코스, {SITE_NAME}",
            f"<b>{sido} 지역을 짚어 주셨습니다</b><br>{prof['h1_sub']}",
            prof["intro"],
            sido,
            breadcrumbs=[("홈", f"{DOMAIN}/"), (sido, sido_url)]
        ))
        for gu in gus:
            g_title, g_desc, g_h1, g_sub = get_gu_profile(sido, gu)
            gu_url = f"{DOMAIN}{encode_path([sido, gu])}"
            urls.append(render_page(
                [sido, gu],
                g_title,
                g_desc,
                f"{gu}, {sido} {gu}, {SITE_NAME}",
                g_h1,
                g_sub,
                f"{sido} {gu}",
                breadcrumbs=[("홈", f"{DOMAIN}/"), (sido, sido_url), (gu, gu_url)]
            ))

    today = datetime.now().strftime("%Y-%m-%d")
    sitemap_entries = "\n".join(
        f'  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{"1.0" if u == f"{DOMAIN}/" else "0.8"}</priority></url>'
        for u in urls
    )
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sitemap_entries}\n</urlset>'

    with open(os.path.join(OUTPUT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    with open(os.path.join(OUTPUT_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nUser-agent: Yeti\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")

    print(f"DONE: {len(urls)} pages")


if __name__ == "__main__":
    main()