# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd

# ================= DATA DEFINITIONS =================

UI = {
    "en": {
        "title": "🧠 MBTI Preference Assessment",
        "intro": "Select the statement that describes **your typical behavior**, not your ideal self. There are no right or wrong answers. Trust your first instinct.",
        "submit": "Submit Assessment",
        "error": "Please answer all 24 questions.",
        "result_title": "Your Preference Profile",
        "strength_title": "Preference Strength",
        "desc_title": "Cognitive Style Overview",
        "compat_title": "🤝 Commonly Harmonious Types",
        "growth_title": "🌱 Areas for Development",
        "disclaimer": "⚠️ Note: MBTI measures preferences, not abilities. Compatibility depends on maturity, values, and communication skills, not type alone."
    },
    "ja": {
        "title": "🧠 MBTI 好機性評価",
        "intro": "**普段の自分**に当てはまる方を選んでください。正解不正解はありません。直感に頼ってください。",
        "submit": "評価を送信",
        "error": "すべての24問に回答してください。",
        "result_title": "あなたの好みプロファイル",
        "strength_title": "好機の強さ",
        "desc_title": "認知スタイルの概要",
        "compat_title": "🤝 相性が良いタイプ",
        "growth_title": "🌱 成長領域",
        "disclaimer": "⚠️ 注意：MBTIは好機を測定するものであり、能力ではありません。相性は成熟度、価値観、コミュニケーションスキルにも依存します。"
    }
}

# 24 Questions: [E/I:0-5, S/N:6-11, T/F:12-17, J/P:18-23]
# A = 1st letter, B = 2nd letter
Q = [
    # E/I
    {"en": {"A": "After socializing, I usually feel energized", "B": "After socializing, I usually feel drained"},
     "ja": {"A": "人付き合いの後、私は通常エネルギーを感じる", "B": "人付き合いの後、私は通常疲弊を感じる"}},
    {"en": {"A": "I think out loud to clarify my thoughts", "B": "I reflect internally before speaking"},
     "ja": {"A": "考えを整理するために声に出して話す", "B": "話す前に頭の中で整理する"}},
    {"en": {"A": "I prefer learning by diving in and doing", "B": "I prefer researching and planning before acting"},
     "ja": {"A": "飛び込んで実践して学ぶことを好む", "B": "行動前に調査・計画することを好む"}},
    {"en": {"A": "I remember conversations better than details I've read", "B": "I remember observed details better than conversations"},
     "ja": {"A": "読んだ詳細より会話内容をよく覚える", "B": "会話より観察した詳細をよく覚える"}},
    {"en": {"A": "In groups, I naturally initiate discussion", "B": "In groups, I listen and contribute when I have something specific"},
     "ja": {"A": "グループでは自然に話題を進める", "B": "グループでは聞き、特定のことがあるときだけ発言する"}},
    {"en": {"A": "My ideal downtime involves people and activities", "B": "My ideal downtime is quiet and solitary"},
     "ja": {"A": "理想の休日は人々や活動を含む", "B": "理想の休日は静かで一人の時間"}},
    # S/N
    {"en": {"A": "I focus on concrete facts and practical details", "B": "I focus on patterns, meanings, and possibilities"},
     "ja": {"A": "具体的な事実と実践的な詳細に注目する", "B": "パターン、意味、可能性に注目する"}},
    {"en": {"A": "I trust what has been proven and works reliably", "B": "I trust what could be innovative and untested"},
     "ja": {"A": "実証され確実なものを信頼する", "B": "革新的で未検証のものを信頼する"}},
    {"en": {"A": "I describe events step-by-step as they happened", "B": "I describe events by highlighting themes or implications"},
     "ja": {"A": "出来事を時系列で具体的に説明する", "B": "出来事のテーマや含意を強調して説明する"}},
    {"en": {"A": "I prefer straightforward, literal communication", "B": "I enjoy metaphorical or abstract communication"},
     "ja": {"A": "直接的で文字通りのコミュニケーションを好む", "B": "比喩的・抽象的なコミュニケーションを楽しむ"}},
    {"en": {"A": "When solving problems, I rely on past experience", "B": "When solving problems, I generate novel approaches"},
     "ja": {"A": "問題解決では過去の経験に頼る", "B": "問題解決では新しいアプローチを生み出す"}},
    {"en": {"A": "I get impatient when ideas remain theoretical", "B": "I get impatient when ideas ignore future potential"},
     "ja": {"A": "アイデアが理論的だと焦る", "B": "アイデアが将来の可能性を無視すると焦る"}},
    # T/F
    {"en": {"A": "I decide based on logical consistency and criteria", "B": "I decide based on values and human impact"},
     "ja": {"A": "論理的整合性と基準で判断する", "B": "価値観と人間への影響で判断する"}},
    {"en": {"A": "I prioritize fairness and equal treatment", "B": "I prioritize empathy and individual circumstances"},
     "ja": {"A": "公正さと平等な扱いを優先する", "B": "共感と個々の事情を優先する"}},
    {"en": {"A": "I prefer direct feedback focused on improvement", "B": "I prefer feedback that acknowledges effort and morale"},
     "ja": {"A": "改善に焦点を当てた直接的なフィードバックを好む", "B": "努力と士気を認めるフィードバックを好む"}},
    {"en": {"A": "In arguments, I focus on logical flaws", "B": "In arguments, I focus on relational impact"},
     "ja": {"A": "議論では論理的欠陥に注目する", "B": "議論では関係への影響に注目する"}},
    {"en": {"A": "Competence should come before harmony", "B": "Harmony should come before pure efficiency"},
     "ja": {"A": "有能さは調和より優先されるべき", "B": "調和は純粋な効率性より優先されるべき"}},
    {"en": {"A": "I resolve conflicts by addressing the issue factually", "B": "I resolve conflicts by preserving mutual understanding"},
     "ja": {"A": "事実を整理して衝突を解決する", "B": "相互理解を保って衝突を解決する"}},
    # J/P
    {"en": {"A": "I prefer clear schedules and decided plans", "B": "I prefer flexibility and keeping options open"},
     "ja": {"A": "明確なスケジュールと決定された計画を好む", "B": "柔軟性と選択肢の開放を好む"}},
    {"en": {"A": "I feel satisfied when tasks are completed and closed", "B": "I feel satisfied when exploring and adapting"},
     "ja": {"A": "タスクが完了・終了すると満足する", "B": "探索と適応を楽しんでいると満足する"}},
    {"en": {"A": "I like lists and following them strictly", "B": "I like working spontaneously and adjusting"},
     "ja": {"A": "リストを作り厳密に従うことを好む", "B": "即興で働き調整することを好む"}},
    {"en": {"A": "Deadlines motivate me to plan ahead", "B": "Deadlines motivate me to focus at the end"},
     "ja": {"A": "締切は前もって計画する動機となる", "B": "締切は最後に集中する動機となる"}},
    {"en": {"A": "I prefer organized, predictable environments", "B": "I prefer dynamic, ever-changing environments"},
     "ja": {"A": "整理整頓された予測可能な環境を好む", "B": "動的で絶えず変化する環境を好む"}},
    {"en": {"A": "I decide quickly once options are weighed", "B": "I keep gathering info until the last moment"},
     "ja": {"A": "選択肢を衡量したらすぐに決断する", "B": "最後の瞬間まで情報を集め続ける"}}
]

# Type Database (Cognitive Function Aligned)
TYPES = {
    "ISTJ": {"en": {"d": "Introverted Sensing + Extraverted Thinking. Reliable, structured, and detail-oriented. Values tradition and practical results.", "c": ["ESTJ","ESFJ","INTJ"], "g": "Flexibility, abstract theorizing, emotional expression"},
             "ja": {"d": "内向感覚+外向思考。信頼性が高く構造的、詳細重視。伝統と実践的成果を価値視。", "c": ["ESTJ","ESFJ","INTJ"], "g": "柔軟性、抽象的理論構築、感情表現"}},
    "ISFJ": {"en": {"d": "Introverted Sensing + Extraverted Feeling. Dedicated, observant, and supportive. Creates stability through service and harmony.", "c": ["ISTJ","INFJ","ESFJ"], "g": "Spontaneity, assertive confrontation, strategic risk-taking"},
             "ja": {"d": "内向感覚+外向感情。献身的で観察力があり支援的。奉仕と調和で安定を築く。", "c": ["ISTJ","INFJ","ESFJ"], "g": "即興性、対立的な主張、戦略的リスクテイク"}},
    "INFJ": {"en": {"d": "Introverted Intuition + Extraverted Feeling. Insightful, principled, and visionary. Driven to help others align with deeper meaning.", "c": ["ENFJ","INFP","ISFJ"], "g": "Data-heavy analysis, emotional detachment, rigid scheduling"},
             "ja": {"d": "内向直観+外向感情。洞察力に優れ原則重視、未来志向。他者を深い意味と整合させることを驅動。", "c": ["ENFJ","INFP","ISFJ"], "g": "データ中心分析、感情的距離感、硬直したスケジュール"}},
    "INTJ": {"en": {"d": "Introverted Intuition + Extraverted Thinking. Strategic, independent, and systems-minded. Optimizes long-term vision through logic.", "c": ["ENTJ","INTP","ENFP"], "g": "Social spontaneity, empathetic flexibility, routine maintenance"},
             "ja": {"d": "内向直観+外向思考。戦略的で独立心、システム志向。論理で長期ビジョンを最適化。", "c": ["ENTJ","INTP","ENFP"], "g": "社交的即興性、共感的柔軟性、ルーティン維持"}},
    "ISTP": {"en": {"d": "Introverted Thinking + Extraverted Sensing. Analytical, adaptable, and hands-on. Solves problems through trial, error, and efficiency.", "c": ["ESTP","INTP","ESTJ"], "g": "Long-term planning, emotional articulation, group coordination"},
             "ja": {"d": "内向思考+外向感覚。分析的で適応力あり実践的。試行錯誤と効率で問題解決。", "c": ["ESTP","INTP","ESTJ"], "g": "長期計画、感情の言語化、グループ調整"}},
    "ISFP": {"en": {"d": "Introverted Feeling + Extraverted Sensing. Authentic, aesthetic, and present-focused. Expresses values through action and lived experience.", "c": ["INFP","ESFP","ESFJ"], "g": "Theoretical abstraction, rigid scheduling, assertive leadership"},
             "ja": {"d": "内向感情+外向感覚。本物で美的、現在志向。価値観を行動と実体験で表現。", "c": ["INFP","ESFP","ESFJ"], "g": "理論的抽象化、硬直したスケジュール、断固たる指導力"}},
    "INTP": {"en": {"d": "Introverted Thinking + Extraverted Intuition. Curious, logical, and innovative. Maps possibilities through internal frameworks.", "c": ["ENTP","INFJ","ISTP"], "g": "Emotional processing, routine execution, decisive action"},
             "ja": {"d": "内向思考+外向直観。好奇心旺盛で論理的、革新性。内部枠組みで可能性をマッピング。", "c": ["ENTP","INFJ","ISTP"], "g": "感情処理、ルーティン実行、決断力"}},
    "ENTP": {"en": {"d": "Extraverted Intuition + Introverted Thinking. Debating, inventive, and opportunity-driven. Synthesizes ideas to challenge conventions.", "c": ["ENTJ","INTJ","INFP"], "g": "Detail orientation, consistent follow-through, emotional attunement"},
             "ja": {"d": "外向直観+内向思考。論争的で発明好き、機会志向。アイデアを統合して常識を挑戦。", "c": ["ENTJ","INTJ","INFP"], "g": "詳細指向、一貫したフォローアップ、感情的同調"}},
    "ESFP": {"en": {"d": "Extraverted Sensing + Introverted Feeling. Energetic, spontaneous, and people-centered. Creates joy through shared experiences.", "c": ["ESTP","ISFP","ESFJ"], "g": "Theoretical planning, long-term strategy, conflict avoidance"},
             "ja": {"d": "外向感覚+内向感情。エネルギッシュで即興的、人々中心。共有体験で喜びを創造。", "c": ["ESTP","ISFP","ESFJ"], "g": "理論的計画、長期戦略、対立回避"}},
    "ENTJ": {"en": {"d": "Extraverted Thinking + Introverted Intuition. Commanding, efficient, and strategic. Mobilizes resources to achieve large-scale goals.", "c": ["INTJ","ENTP","ESTJ"], "g": "Emotional nuance, flexible pacing, collaborative consensus-building"},
             "ja": {"d": "外向思考+内向直観。統率力で効率的、戦略的。リソースを動員して大規模目標を達成。", "c": ["INTJ","ENTP","ESTJ"], "g": "感情的微妙さ、柔軟なペース、協力的合意形成"}},
    "ESTJ": {"en": {"d": "Extraverted Thinking + Introverted Sensing. Organized, pragmatic, and decisive. Maintains order through clear standards and follow-through.", "c": ["ISTJ","ESFJ","ESTP"], "g": "Abstract exploration, empathetic flexibility, open-ended experimentation"},
             "ja": {"d": "外向思考+内向感覚。組織的で実用的、決断力。明確な基準と実行で秩序を維持。", "c": ["ISTJ","ESFJ","ESTP"], "g": "抽象的探求、共感的柔軟性、オープンエンド実験"}},
    "ENFP": {"en": {"d": "Extraverted Intuition + Introverted Feeling. Enthusiastic, connective, and idealistic. Inspires others through possibility and authenticity.", "c": ["ENFJ","INFP","INTP"], "g": "Systematic execution, detail management, boundary setting"},
             "ja": {"d": "外向直観+内向感情。熱心でつながり重視、理想主義的。可能性と真実性で他者を鼓舞。", "c": ["ENFJ","INFP","INTP"], "g": "系統的実行、詳細管理、境界線設定"}},
    "ENFJ": {"en": {"d": "Extraverted Feeling + Introverted Intuition. Charismatic, empathetic, and developmental. Guides groups toward shared growth.", "c": ["INFJ","ESFJ","ENTJ"], "g": "Objective detachment, solitary reflection, data-heavy analysis"},
             "ja": {"d": "外向感情+内向直観。カリスマ的で共感的、発達志向。グループを共有成長へ誘導。", "c": ["INFJ","ESFJ","ENTJ"], "g": "客観的距離感、孤独な内省、データ中心分析"}},
    "ESFJ": {"en": {"d": "Extraverted Feeling + Introverted Sensing. Cooperative, harmonious, and practical. Builds community through care, routine, and inclusion.", "c": ["ISTJ","INFJ","ENFJ"], "g": "Independent critique, abstract theorizing, spontaneous deviation"},
             "ja": {"d": "外向感情+内向感覚。協調的で調和的、実践的。ケアとルーティンと包含でコミュニティを構築。", "c": ["ISTJ","INFJ","ENFJ"], "g": "独立的批判、抽象的理論構築、即興的逸脱"}},
    "ESTP": {"en": {"d": "Extraverted Sensing + Introverted Thinking. Bold, resourceful, and action-oriented. Navigates real-world dynamics through quick adaptation.", "c": ["ISTP","ESFP","ENTP"], "g": "Long-term visioning, theoretical depth, emotional vulnerability"},
             "ja": {"d": "外向感覚+内向思考。大胆で資源活用、行動志向。現実のダイナミクスを素早い適応で航海。", "c": ["ISTP","ESFP","ENTP"], "g": "長期ビジョン構築、理論的深み、感情的脆弱性の表現"}},
    "INFP": {"en": {"d": "Introverted Feeling + Extraverted Intuition. Principled, imaginative, and values-driven. Seeks authenticity and meaning in all experiences.", "c": ["ISTP","ESFP","ENTP"], "g": "Objective detachment, structured execution, conflict confrontation"},
             "ja": {"d": "内向感情+外向直観。原則重視で想像力豊か、価値観駆動。全体験において真実性と意義を追求。", "c": ["ISTP","ESFP","ENTP"], "g": "客観的距離感、構造的実行、対立への直面"}}
}

# ================= APP LOGIC =================

def calculate_profile(answers):
    dims, strengths = [], []
    # E/I:0-5, S/N:6-11, T/F:12-17, J/P:18-23
    for start, letters in [(0,"EI"), (6,"SN"), (12,"TF"), (18,"JP")]:
        chunk = answers[start:start+6]
        a, b = chunk.count("A"), chunk.count("B")
        diff = a - b
        dims.append(letters[0] if diff > 0 else letters[1] if diff < 0 else "X")
        strengths.append(abs(diff)/6.0)
    return "".join(dims), strengths

def safe_type_key(code):
    # Replace balanced "X" with closest dominant for DB lookup
    return code.replace("X","") or "INTJ"

def main():
    if "lang" not in st.session_state: st.session_state.lang = "en"
    
    col1, col2, col3 = st.columns([3,1,3])
    with col2:
        st.session_state.lang = st.selectbox("🌐 Language / 言語", ["en","ja"], index=["en","ja"].index(st.session_state.lang), label_visibility="collapsed", key="lang_tog")
        
    L = UI[st.session_state.lang]
    st.title(L["title"])
    st.info(L["intro"])
    st.markdown("---")
    
    with st.form("mbti_v2"):
        for i, q in enumerate(Q):
            lang = q[st.session_state.lang]
            st.markdown(f"**{i+1}.**")
            opt = st.radio("", [lang["A"], lang["B"]], label_visibility="collapsed", key=f"q{i}")
        sub = st.form_submit_button(L["submit"], use_container_width=True, type="primary")
            
    if sub:
        ans = []
        valid = True
        for i in range(24):
            v = st.session_state.get(f"q{i}")
            if v is None: valid, ans = False, []
            else: ans.append("A" if v==Q[i][st.session_state.lang]["A"] else "B")
            
        if not valid or len(ans)<24:
            st.error(L["error"])
        else:
            code, strg = calculate_profile(ans)
            tdb = TYPES[safe_type_key(code)][st.session_state.lang]
            
            st.success(f"**{L['result_title']}: {code}**")
            st.markdown("---")
            
            c1, c2 = st.columns(2)
            with c1:
                st.subheader(f"📊 {L['strength_title']}")
                labels = ["E/I", "S/N", "T/F", "J/P"]
                df = pd.DataFrame({"Dimension": labels, "Strength %": [int(s*100) for s in strg]})
                st.bar_chart(df.set_index("Dimension"))
                if "X" in code:
                    st.caption("🔵 'X' = Balanced preference. No strong lean detected.")
                    
            with c2:
                st.subheader(f"📘 {L['desc_title']}")
                st.write(tdb["d"])
                
            st.markdown("---")
            c3, c4 = st.columns(2)
            with c3:
                st.subheader(L["compat_title"])
                for t in tdb["c"]: st.caption(f"✅ {t}")
            with c4:
                st.subheader(L["growth_title"])
                st.caption(f"🌱 {tdb['g']}")
                
            st.warning(L["disclaimer"])

if __name__ == "__main__":
    main()