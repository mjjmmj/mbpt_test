# -*- coding: utf-8 -*-
import streamlit as st

# ================= DATA DEFINITIONS =================

UI_DATA = {
    "en": {
        "title": "? Mini-MBTI Personality Test",
        "intro": "Answer based on **your natural behavior**, not what you think you *should* do. Select the option that resonates most.",
        "submit": "Submit Results",
        "error": "Please answer all 12 questions.",
        "result_title": "Your MBTI Type",
        "desc_title": "Profile Description",
        "compat_title": "? Most Compatible Types",
        "challenge_title": "?? Potentially Challenging Types",
        "tip": "? Tip: Compatibility indicates shared communication styles. Differences can be bridged with mutual understanding.",
        "disclaimer": "*This test is for self-reflection only. Not a clinical diagnosis.*"
    },
    "ja": {
        "title": "? ミニMBTI性格テスト",
        "intro": "**自然な自分の反応**で答えてください。「こうあるべき」ではなく、本当に共感する方を選んでください。",
        "submit": "結果を送信",
        "error": "すべての12問に回答してください。",
        "result_title": "あなたのMBTIタイプ",
        "desc_title": "タイプの特徴",
        "compat_title": "? 相性の良いタイプ",
        "challenge_title": "?? 注意が必要な相性",
        "tip": "? ヒント：相性はコミュニケーションスタイルの類似性を示します。違いは相互理解で乗り越えられます。",
        "disclaimer": "*このテストは自己理解を目的としています。臨床診断ではありません。*"
    }
}

QUESTIONS = [
    {"en": {"q": "After a long week, I recharge best by...", "A": "Going out with friends or attending an event.", "B": "Spending alone time with a hobby or reading."},
     "ja": {"q": "長い1週間を過ごした後、私はこうすることでエネルギーを充電します...", "A": "友達と出かけることやイベントに参加すること", "B": "一人の時間や趣味に没頭すること"}},
    {"en": {"q": "In a large group, I typically...", "A": "Feel energized and find it easy to talk to people.", "B": "Feel drained and prefer to observe rather than lead."},
     "ja": {"q": "大勢のグループにいるとき、通常私は...", "A": "エネルギーを感じ、人に話しかけやすい", "B": "疲れを感じ、主導するより観察を好む"}},
    {"en": {"q": "When thinking, I...", "A": "Often say things out loud before finishing the thought.", "B": "Think in my head and feel awkward if interrupted."},
     "ja": {"q": "考えを巡らすとき、私は...", "A": "考えがまとまるまで声に出すことが多い", "B": "頭の中で考え、中断されると落ち着かない"}},
    {"en": {"q": "I prefer my tasks to have...", "A": "Clear, step-by-step instructions and practical applications.", "B": "Freedom to explore abstract possibilities and connections."},
     "ja": {"q": "タスクについては、こうあることを好みます...", "A": "明確でステップバイステップの手順があり、実用的なこと", "B": "抽象的な可能性や繋がり自由に探求できること"}},
    {"en": {"q": "When watching a movie, I usually enjoy...", "A": "The realistic plot and character relationships.", "B": "The philosophical themes and visual imagination."},
     "ja": {"q": "映画を見る時、通常こうすることに喜びを感じます...", "A": "現実的なプロットや登場人物の関係性", "B": "哲学的なテーマや視覚的な想像力"}},
    {"en": {"q": "If I were to learn a new skill, I would...", "A": "Want to see immediate, tangible results.", "B": "Want to understand the underlying theory first."},
     "ja": {"q": "新しいスキルを学ぶとき、私は...", "A": "即時で目に見える結果を出したい", "B": "まず基礎理論を理解したい"}},
    {"en": {"q": "When facing a difficult choice, I prioritize...", "A": "Logic, facts, and fairness above all.", "B": "How the decision will affect people's feelings and harmony."},
     "ja": {"q": "難しい選択に直面したとき、私が最優先するのは...", "A": "何より論理、事実、公正さ", "B": "その決定が人々の感情や調和に与える影響"}},
    {"en": {"q": "I believe that being honest is more important than...", "A": "Avoiding hurt feelings.", "B": "Keeping the peace or being tactful."},
     "ja": {"q": "私は正直であることが、これよりも重要だと考えます...", "A": "相手を傷つけないこと", "B": "平和を保つことや円滑な対応"}},
    {"en": {"q": "When giving feedback to a friend, I am more likely to...", "A": "Point out mistakes directly to help them improve.", "B": "Soften the blow to make them feel supported."},
     "ja": {"q": "友達にフィードバックする際、私はこうしがちです...", "A": "改善を促すためにミスに直接言及する", "B": "支えられていると感じさせるよう柔らかく伝える"}},
    {"en": {"q": "I describe my daily life as...", "A": "Structured with a routine and a set schedule.", "B": "Flexible and adaptable to whatever comes up."},
     "ja": {"q": "私の日常生活はこうだと形容できます...", "A": "ルーティンと決まったスケジュールで構造化されている", "B": "柔軟で、出来事に応じて適応できる"}},
    {"en": {"q": "When a project is due, I usually...", "A": "Set a deadline for myself to ensure I finish early.", "B": "Leave until the last few minutes to work more efficiently."},
     "ja": {"q": "プロジェクトの期限が近づくと、通常私は...", "A": "早めに終わらせるよう自分にデッドラインを設定する", "B": "効率よく作業できるよう最後の数分まで残す"}},
    {"en": {"q": "I generally prefer my environment to be...", "A": "Organized, closed, and finished.", "B": "Open, unfinished, and allowing new changes."},
     "ja": {"q": "一般的に、私は環境がこうであることを好みます...", "A": "整頓されていて、閉じていて、完了している状態", "B": "開放的で、未完成であり、新しい変化を受け入れられる状態"}}
]

TYPE_DB = {
    "ISTJ": {"en": {"t": "The Logistician", "d": "Practical, fact-minded, and reliable. You value order, responsibility, and tradition.", "c": ["ESTJ", "ESTP", "INTJ"], "x": ["INFP", "ENFP"]},
             "ja": {"t": "実務家", "d": "実用的で事実を重視し、信頼性が高い。秩序、責任、伝統を大切にします。", "c": ["ESTJ", "ESTP", "INTJ"], "x": ["INFP", "ENFP"]}},
    "ISFJ": {"en": {"t": "The Protector", "d": "Caring, dedicated, and conscientious. You prioritize harmony and service to others.", "c": ["ISTJ", "INFJ", "ESFJ"], "x": ["ENTP", "INTP"]},
             "ja": {"t": "保護者", "d": "気配りがあり、誠実で責任感が強い。調和と他者への奉仕を最優先します。", "c": ["ISTJ", "INFJ", "ESFJ"], "x": ["ENTP", "INTP"]}},
    "INFJ": {"en": {"t": "The Advocate", "d": "Insightful, imaginative, and strategic. You often have a strong vision for helping others.", "c": ["ENFJ", "INFP", "ISFJ"], "x": ["ESTJ", "ISTP"]},
             "ja": {"t": "提唱者", "d": "洞察力に優れ、想像力と戦略性がある。他者を支援するための明確なビジョンを持ちます。", "c": ["ENFJ", "INFP", "ISFJ"], "x": ["ESTJ", "ISTP"]}},
    "INTJ": {"en": {"t": "The Architect", "d": "Strategic, visionary, and independent. You excel at planning and executing complex systems.", "c": ["ENTJ", "INTP", "ENFP"], "x": ["ESFJ", "ISFP"]},
             "ja": {"t": "建築家", "d": "戦略的で未来志向、独立心がある。複雑なシステムの計画と実行に優れます。", "c": ["ENTJ", "INTP", "ENFP"], "x": ["ESFJ", "ISFP"]}},
    "ISTP": {"en": {"t": "The Virtuoso", "d": "Bold, practical, and excellent with tools. You prefer hands-on action over theoretical discussion.", "c": ["ESTP", "INTP", "ESTJ"], "x": ["ISFJ", "INFJ"]},
             "ja": {"t": "実践家", "d": "大胆で実用的、技術や道具に長けている。理論的議論より実践的な行動を好みます。", "c": ["ESTP", "INTP", "ESTJ"], "x": ["ISFJ", "INFJ"]}},
    "ISFP": {"en": {"t": "The Adventurer", "d": "Artistic, sensitive, and active. You live for the moment and express yourself through actions.", "c": ["INFP", "ESFP", "ESFJ"], "x": ["INTJ", "ENTJ"]},
             "ja": {"t": "冒険家", "d": "芸術的で感受性豊か、活動的。今の瞬間を重視し、行動で自己表現します。", "c": ["INFP", "ESFP", "ESFJ"], "x": ["INTJ", "ENTJ"]}},
    "INTP": {"en": {"t": "The Logician", "d": "Creative, independent, and inventive. You are always searching for deeper truths and patterns.", "c": ["ENTP", "INFJ", "ISTP"], "x": ["ESFJ", "ISFP"]},
             "ja": {"t": "論理学者", "d": "創造的で独立心があり、発明好き。深い真実やパターンを常に探求します。", "c": ["ENTP", "INFJ", "ISTP"], "x": ["ESFJ", "ISFP"]}},
    "ENTP": {"en": {"t": "The Debater", "d": "Smart, curious, and inventive. You love brainstorming and challenging conventional ideas.", "c": ["ENTJ", "INTJ", "INFP"], "x": ["ISTJ", "ISFJ"]},
             "ja": {"t": "論客", "d": "聡明で好奇心旺盛、発明好き。ブレインストーミングや常識への挑戦を楽しみます。", "c": ["ENTJ", "INTJ", "INFP"], "x": ["ISTJ", "ISFJ"]}},
    "ESFP": {"en": {"t": "The Entertainer", "d": "Enthusiastic, energetic, and fun-loving. You bring excitement and spontaneity to any situation.", "c": ["ESTP", "ISFP", "ESFJ"], "x": ["INTJ", "INFJ"]},
             "ja": {"t": "エンターテイナー", "d": "熱心で活力があり、楽しさを重視。どんな場にも興奮と自発性をもたらします。", "c": ["ESTP", "ISFP", "ESFJ"], "x": ["INTJ", "INFJ"]}},
    "ENTJ": {"en": {"t": "The Commander", "d": "Charismatic, commanding, and strong-willed. You naturally organize people and resources.", "c": ["INTJ", "ENTP", "ESTJ"], "x": ["INFP", "ISFP"]},
             "ja": {"t": "指揮官", "d": "カリスマ的で統率力があり、意志が強い。人や資源を自然に組織化します。", "c": ["INTJ", "ENTP", "ESTJ"], "x": ["INFP", "ISFP"]}},
    "ESTJ": {"en": {"t": "The Executive", "d": "Factual, efficient, and organized. You value structure, results, and clear hierarchies.", "c": ["ISTJ", "ESFJ", "ESTP"], "x": ["INFP", "ENFP"]},
             "ja": {"t": "執行者", "d": "事実重視で効率的、整理整頓が得意。構造、成果、明確な階層を重視します。", "c": ["ISTJ", "ESFJ", "ESTP"], "x": ["INFP", "ENFP"]}},
    "ENFP": {"en": {"t": "The Campaigner", "d": "Creative, sociable, and enthusiastic. You connect with people and inspire them with new possibilities.", "c": ["ENFJ", "INFP", "INTP"], "x": ["ISTJ", "ESTJ"]},
             "ja": {"t": "キャンペーン担当", "d": "創造的で社交的、熱心。人々と繋がり、新しい可能性で彼らを鼓舞します。", "c": ["ENFJ", "INFP", "INTP"], "x": ["ISTJ", "ESTJ"]}},
    "ENFJ": {"en": {"t": "The Teacher", "d": "Charismatic, inspiring, and encouraging. You help others grow and build strong communities.", "c": ["INFJ", "ESFJ", "ESTJ"], "x": ["INTP", "ENTP"]},
             "ja": {"t": "指導者", "d": "カリスマ的で鼓舞し、応援する。他者の成長を助け、強いコミュニティを築きます。", "c": ["INFJ", "ESFJ", "ESTJ"], "x": ["INTP", "ENTP"]}},
    "ESFJ": {"en": {"t": "The Consul", "d": "Cooperative, warm, and friendly. You are always ready to help and maintain social harmony.", "c": ["ISTJ", "INFJ", "ENFJ"], "x": ["INTP", "ENTP"]},
             "ja": {"t": "世話役", "d": "協調的で温かく、友好的。常に人を助け、社会的調和を維持しようとします。", "c": ["ISTJ", "INFJ", "ENFJ"], "x": ["INTP", "ENTP"]}},
    "ESTP": {"en": {"t": "The Entrepreneur", "d": "Bold, smart, and energetic. You thrive in fast-paced environments and love taking action.", "c": ["ISTP", "ESFP", "ENTP"], "x": ["INFJ", "INFP"]},
             "ja": {"t": "起業家", "d": "大胆で聡明、エネルギッシュ。速いペースの環境で活躍し、行動を楽しみます。", "c": ["ISTP", "ESFP", "ENTP"], "x": ["INFJ", "INFP"]}},
    "INFP": {"en": {"t": "The Mediator", "d": "Poetic, imaginative, and idealistic. You care deeply about personal values and empathy.", "c": ["ISTP", "ESFP", "ENTP"], "x": ["ESTJ", "ESFJ"]},
             "ja": {"t": "調停者", "d": "詩的で想像力豊か、理想主義的。個人価値観と共感能力を深く大切にします。", "c": ["ISTP", "ESFP", "ENTP"], "x": ["ESTJ", "ESFJ"]}}
}

# ================= APP LOGIC =================

def main():
    if "lang" not in st.session_state:
        st.session_state.lang = "en"
        
    col1, col2, col3 = st.columns([3, 1, 3])
    with col2:
        st.session_state.lang = st.selectbox(
            "Language / 言語",
            options=["en", "ja"],
            index=["en", "ja"].index(st.session_state.lang),
            label_visibility="collapsed",
            key="lang_toggle"
        )

    L = UI_DATA[st.session_state.lang]
    
    st.title(L["title"])
    st.markdown(L["intro"])
    st.markdown("---")

    with st.form("mbti_form"):
        for i, q_data in enumerate(QUESTIONS):
            lang_q = q_data[st.session_state.lang]
            st.markdown(f"**{i+1}. {lang_q['q']}**")
            opts = [f"A: {lang_q['A']}", f"B: {lang_q['B']}"]
            st.radio("", opts, label_visibility="collapsed", key=f"q_{i}")
            
        submitted = st.form_submit_button(L["submit"], use_container_width=True, type="primary")

    if submitted:
        answers = []
        all_answered = True
        for i in range(12):
            val = st.session_state.get(f"q_{i}")
            if val is None:
                all_answered = False
                break
            answers.append("A" if val.startswith("A") else "B")

        if not all_answered or len(answers) < 12:
            st.error(L["error"])
        else:
            dims = []
            for start in range(0, 12, 3):
                chunk = answers[start:start+3]
                a_count = chunk.count("A")
                if start == 0: dims.append("E" if a_count > 1 else "I")
                elif start == 3: dims.append("S" if a_count > 1 else "N")
                elif start == 6: dims.append("T" if a_count > 1 else "F")
                elif start == 9: dims.append("J" if a_count > 1 else "P")
                
            mbti_type = "".join(dims)
            type_info = TYPE_DB[mbti_type][st.session_state.lang]
            
            st.success(f"**{L['result_title']}: {mbti_type}** ({type_info['t']})")
            st.markdown("---")
            
            c1, c2 = st.columns(2)
            with c1:
                st.subheader(f"? {L['desc_title']}")
                st.write(type_info['d'])
                
            with c2:
                st.subheader("? Compatibility")
                st.markdown(f"**{L['compat_title']}**")
                for t in type_info['c']:
                    st.caption(f"? {t}")
                st.markdown(f"**{L['challenge_title']}**")
                for t in type_info['x']:
                    st.caption(f"?? {t}")
                    
            st.info(L["tip"])
            st.caption(L["disclaimer"])

if __name__ == "__main__":
    main()