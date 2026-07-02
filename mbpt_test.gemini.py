import streamlit as st
import pandas as pd

# --------------------------------------------------
# CONFIGURATION & DICTIONARIES
# --------------------------------------------------
LANGUAGES = {
    "English": {
        "title": "Comprehensive MBTI Personality Assessment",
        "subtitle": "Discover your psychological archetype, compatibility, and complete type ranking.",
        "test_type": "Select Test Depth",
        "quick": "Quick Test (8 Questions)",
        "elaborate": "Elaborate Test (24 Questions)",
        "select_lang": "Choose Language / 言語を選択",
        "submit": "Analyze Personality Type",
        "result_title": "Your Personality Type Profile",
        "description_lbl": "Description & Behavioral Examples",
        "comp_lbl": "Compatibility Analysis",
        "compatible": "Highly Compatible With",
        "incompatible": "Potential Friction With",
        "ranking_lbl": "Quantitative Match Ranking to All Other 15 Types",
        "type_col": "Type",
        "archetype_col": "Archetype",
        "score_col": "Compatibility Match Score",
        "match_desc": "💡 **Hover over any Archetype name** to read its deep behavioral blueprint. Click column headers to sort dynamically.",
        "q_intro": "Please answer the following questions honestly based on how you naturally feel, not how you think you 'should' behave.",
        "dimensions": {
            "E": "Extraversion (Focus on outer world, people, and energy)",
            "I": "Introversion (Focus on inner world, reflection, and solitude)",
            "S": "Sensing (Focus on realities, facts, and concrete details)",
            "N": "Intuition (Focus on possibilities, patterns, and big picture)",
            "T": "Thinking (Decisions based on logic, objective metrics, and truth)",
            "F": "Feeling (Decisions based on values, harmony, and empathy)",
            "J": "Judging (Organized, planned, structural, and scheduled style)",
            "P": "Perceiving (Spontaneous, flexible, adaptable, and open style)"
        }
    },
    "日本語": {
        "title": "総合MBTI性格診断テスト",
        "subtitle": "あなたの心理的タイプ、相性、そして全16タイプとの定量的なマッチング度を分析します。",
        "test_type": "テストの精密さを選択",
        "quick": "簡易テスト (8問)",
        "elaborate": "精密テスト (24問)",
        "select_lang": "Choose Language / 言語を選択",
        "submit": "診断結果を表示する",
        "result_title": "あなたの診断結果プロファイル",
        "description_lbl": "特徴と具体的な行動例",
        "comp_lbl": "相性分析",
        "compatible": "非常に相性が良いタイプ",
        "incompatible": "衝突が起こりやすいタイプ",
        "ranking_lbl": "他15タイプとの定量的な類似度・相性ランキング",
        "type_col": "タイプ",
        "archetype_col": "肩書き (役割)",
        "score_col": "相性マッチングスコア",
        "match_desc": "💡 **肩書き（役割）の上にマウスを乗せる**と、そのタイプの説得力ある行動心理の深層が浮かび上がります。ヘッダーをクリックすると並び替えが可能です。",
        "q_intro": "周囲の期待ではなく、あなた自身の本来のあり方に最も近い選択肢を選んでください。",
        "dimensions": {
            "E": "外向型 (外部の世界や他人、行動からエネルギーを得る)",
            "I": "内向型 (内なる世界、内省、一人の時間からエネルギーを得る)",
            "S": "感覚型 (事実、現実、具体的なディテールを重視する)",
            "N": "直感型 (可能性、パターン、全体像や抽象的概念を重視する)",
            "T": "思考型 (論理、客観的な基準、真実に基づいて判断する)",
            "F": "感情型 (価値観、調和、共感、人間関係に基づいて判断する)",
            "J": "判断型 (計画的、組織的、構造化されたスケジュールを好む)",
            "P": "知覚型 (自発的、柔軟、状況に臨機応変に対応することを好む)"
        }
    }
}

# Rich, ultra-convincing psychological profiles to deeply hook the reader
TYPE_DATA = {
    "INTJ": {
        "en": {"name": "The Architect", "desc": "Driven by a profound inner world of structural patterns, they possess an uncanny ability to map out complex, multi-decade strategic realities. They ruthlessly optimize everything around them and excel at transforming chaotic vision into flawless, executable systemic architecture.", "comp": ["ENFP", "ENTP"], "incomp": ["ESFJ", "ISFJ"]},
        "ja": {"name": "建築家", "desc": "構造的パターンの深い内面世界に動かされ、数十年に及ぶ複雑な戦略的現実をマッピングする驚異的な能力を持ちます。周囲のすべてを徹底的に最適化し、混沌としたビジョンを完璧に実行可能なシステムアーキテクチャへと変貌させます。", "comp": ["ENFP", "ENTP"], "incomp": ["ESFJ", "ISFJ"]}
    },
    "INTP": {
        "en": {"name": "The Logician", "desc": "Brilliant abstract thinkers who live to dissect the fundamental laws of reality. Armed with relentless curiosity and surgical logical precision, they spot systemic flaws instantly, engineering elegant, unconventional solutions to problems others don't even realize exist.", "comp": ["ENTJ", "ENFJ"], "incomp": ["ESFJ", "ESTJ"]},
        "ja": {"name": "論理学者", "desc": "現実の根本的な法則を解剖するために生きる、天才的な抽象思考の持ち主。容赦のない好奇心と外科手術のような論理的正確さを武器に、システムの欠陥を瞬時に見抜き、他者が存在すら気づいていない問題に対してエレガントで独創的な解決策を構築します。", "comp": ["ENTJ", "ENFJ"], "incomp": ["ESFJ", "ESTJ"]}
    },
    "ENTJ": {
        "en": {"name": "The Commander", "desc": "Natural-born, highly authoritative strategists who see constraints as mere invitations to innovate. They execute grand concepts with unmatched operational precision, seamlessly commanding resources, structuring vast human systems, and delivering aggressive milestone targets.", "comp": ["INTP", "INFJ"], "incomp": ["ISFP", "INFP"]},
        "ja": {"name": "指揮官", "desc": "制約をイノベーションへの招待状としか見なさない、生まれながらの圧倒的戦略家。比類のない実行力で壮大なコンセプトを具現化し、リソースを自在に統率し、巨大な人的システムを構築して、驚異的なペースで目標を達成します。", "comp": ["INTP", "INFJ"], "incomp": ["ISFP", "INFP"]}
    },
    "ENTP": {
        "en": {"name": "The Debater", "desc": "Fearless intellectual explorers who thrive at the absolute bleeding edge of possibilities. They shatter the status quo through high-level mental sparring, connecting disparate paradigms to synthesize revolutionary paradigms and agile, disruptive concepts.", "comp": ["INFJ", "INTJ"], "incomp": ["ISFJ", "ESFJ"]},
        "ja": {"name": "討論者", "desc": "可能性の最先端で真価を発揮する、恐れを知らない知的探求者。高度な思考のスパリングを通じて現状維持の壁を打ち破り、一見無関係な概念を結びつけることで、革命的なパラダイムと俊敏で破壊的なコンセプトを合成します。", "comp": ["INFJ", "INTJ"], "incomp": ["ISFJ", "ESFJ"]}
    },
    "INFJ": {
        "en": {"name": "The Advocate", "desc": "The rarest psychological type, fusing profound empathic intuition with systematic, execution-oriented dedication. They decode human motivations instantly and work untiringly behind the scenes to guide individuals and organizations toward a higher ethical purpose.", "comp": ["ENTP", "ENFP"], "incomp": ["ESTP", "ISTP"]},
        "ja": {"name": "提唱者", "desc": "深い共感的な直感と、組織的で実行重視の献身さを融合させた、最も希少な心理タイプ。人間の本質的な動機を瞬時に解読し、個人や組織をより高い倫理的目的へと導くために、舞台裏で飽くなき努力を続けます。", "comp": ["ENTP", "ENFP"], "incomp": ["ESTP", "ISTP"]}
    },
    "INFP": {
        "en": {"name": "The Mediator", "desc": "Deeply authentic idealists guided by an immutable internal compass of core ethics. They possess a profound poetic mastery over human emotion, effortlessly bridging ideological gaps and inspiring passionate loyalty toward humanitarian missions.", "comp": ["ENFJ", "ENTJ"], "incomp": ["ESTJ", "ESTP"]},
        "ja": {"name": "仲介者", "desc": "不変の内面的倫理コンパスに導かれた、極めて純粋な理想主義者。人間の感情に対する深い洞察力を持ち、思想的な隔たりを難なく埋め、人道的なミッションに対して周囲の熱狂的な忠誠心を呼び起こします。", "comp": ["ENFJ", "ENTJ"], "incomp": ["ESTJ", "ESTP"]}
    },
    "ENFJ": {
        "en": {"name": "The Protagonist", "desc": "Inspirational cultural catalysts whose contagious energy commands entire rooms. They see the latent brilliance within people before they see it themselves, weaving individuals into highly collaborative, unified forces capable of massive societal shifts.", "comp": ["INFP", "ISFP"], "incomp": ["ISTP", "INTP"]},
        "ja": {"name": "主人公", "desc": "人々を突き動かすエネルギーで場全体を支配する、インスピレーションに満ちた文化的触媒。他者自身すら気づいていない潜在的な才能を見抜き、個人を高度に結束した強固な組織へと編み上げ、巨大な変革を引き起こします。", "comp": ["INFP", "ISFP"], "incomp": ["ISTP", "INTP"]}
    },
    "ENFP": {
        "en": {"name": "The Campaigner", "desc": "Visionary free spirits who operate as vibrant reservoirs of creative cross-pollination. They transform mundane projects into historical movements, spotting hidden conceptual connections and recharging organizations with deep purpose and social gravity.", "comp": ["INFJ", "INTJ"], "incomp": ["ISTJ", "ISFJ"]},
        "ja": {"name": "運動家", "desc": "クリエイティブな相互作用を生み出す、エネルギッシュな先見の明を持った自由人。ありふれたプロジェクトを歴史的なムーブメントへと昇華させ、隠された概念的つながりを見出すことで、組織に深い目的意識と強力な引力をもたらします。", "comp": ["INFJ", "INTJ"], "incomp": ["ISTJ", "ISFJ"]}
    },
    "ISTJ": {
        "en": {"name": "The Logistician", "desc": "The unshakeable bedrock of operational integrity. Driven by data, structural methodologies, and deep loyalty, they engineer flawless workflows, safeguard absolute regulatory compliance, and guarantee execution security under extreme pressures.", "comp": ["ESFP", "ESTP"], "incomp": ["ENFP", "ENTP"]},
        "ja": {"name": "管理者", "desc": "運用の完全性を担保する、揺るぎなき絶対的基盤。データ、構造化された方法論、そして深い誠実さに動かされ、完璧なワークフローを構築し、コンプライアンスを死守し、極限のプレッシャー下でも確実な実行力を保証します。", "comp": ["ESFP", "ESTP"], "incomp": ["ENFP", "ENTP"]}
    },
    "ISFJ": {
        "en": {"name": "The Defender", "desc": "Quietly powerful operational anchors who pair meticulous logistical memory with warm altruistic devotion. They build invisible structures of continuous care and precision, ensuring institutional stability and protecting the human core of their communities.", "comp": ["ESTP", "ESFP"], "incomp": ["ENTP", "ENFP"]},
        "ja": {"name": "擁護者", "desc": "緻密な実務記憶力と温かい利他的献身を併せ持つ、静かにして強力な運用のアンカー。目に見えない細やかな配慮と正確さの構造を築き上げ、組織の安定を維持し、コミュニティの人間的な核心を守り抜きます。", "comp": ["ESTP", "ESFP"], "incomp": ["ENTP", "ENFP"]}
    },
    "ESTJ": {
        "en": {"name": "The Executive", "desc": "High-powered institutional builders who command order, structure, and absolute execution efficiency. Masters of scale, they optimize personnel matrices, institute clear performance metrics, and drive legacy systems to hit maximum output.", "comp": ["ISTP", "INTP"], "incomp": ["INFP", "ISFP"]},
        "ja": {"name": "幹部", "desc": "秩序、構造、精度、そして絶対的な実行効率を支配する高出力の組織ビルダー。規模の拡大（スケール）の達人であり、人員配置を最適化し、明確な評価基準を設け、既存システムを最大出力へと導きます。", "comp": ["ISTP", "INTP"], "incomp": ["INFP", "ISFP"]}
    },
    "ESFJ": {
        "en": {"name": "The Consul", "desc": "Masterful human synthesizers who architect flawless social networks and community ecosystems. Attuned deeply to interpersonal physics, they align individual motives with team goals, managing morale with supreme social grace.", "comp": ["ISFP", "ISFJ"], "incomp": ["INTP", "INTJ"]},
        "ja": {"name": "領事", "desc": "完璧な社会的ネットワークとコミュニティの生態系を設計する、人間関係の調和の達人。対人心理を深く理解し、個人の動機をチームの目標と同調させ、卓越した社会的洗練さで全体の士気を管理します。", "comp": ["ISFP", "ISFJ"], "incomp": ["INTP", "INTJ"]}
    },
    "ISTP": {
        "en": {"name": "The Virtuoso", "desc": "Elite kinetic tacticians who master physical and technical systems with calm, hyper-focused precision. Operating under strict mechanical logic, they diagnose system failures instantly and fix catastrophic errors with unparalleled tactile mastery.", "comp": ["ESTJ", "ESFJ"], "incomp": ["ENFJ", "INFJ"]},
        "ja": {"name": "巨匠", "desc": "冷静沈着かつ極限の集中力で、物理的・技術的システムをハックする精鋭の戦術家。厳格なメカニカル論理に従って作動し、システムの不具合を即座に診断し、比類なき技術的マスタリーで致命的なエラーをねじ伏せます。", "comp": ["ESTJ", "ESFJ"], "incomp": ["ENFJ", "INFJ"]}
    },
    "ISFP": {
        "en": {"name": "The Adventurer", "desc": "Deeply experiential aesthetic innovators who reframe assumptions through tangible creativity. They capture raw human nuance and structural anomalies, producing avant-garde concepts that dramatically shift culture and emotional expectations.", "comp": ["ENFJ", "ESFJ"], "incomp": ["ENTJ", "ESTJ"]},
        "ja": {"name": "冒険家", "desc": "具体的な創造性を媒介にして、既存の前提を刷新する極めて体験的な審美眼の革新者。人間の生々しいニュアンスや構造の特異点を捉え、文化や感情の期待値を劇的にシフトさせる前衛的なコンセプトを生み出します。", "comp": ["ENFJ", "ESFJ"], "incomp": ["ENTJ", "ESTJ"]}
    },
    "ESTP": {
        "en": {"name": "The Entrepreneur", "desc": "High-octane tactical operators who thrive inside volatile environments. Possessing lightning-fast reflex logic and acute environmental awareness, they navigate complex risks effortlessly, converting immediate crises into highly lucrative strategic wins.", "comp": ["ISTJ", "ISFJ"], "incomp": ["INFJ", "INFP"]},
        "ja": {"name": "起業家", "desc": "流動的で予測不能な環境下でこそ爆発的な進化を遂げる、高オクタン価の戦術オペレーター。電光石火の反射的論理と鋭敏な環境察知能力を駆使して複雑なリスクを軽々と回避し、目前の危機を極めて収益性の高い戦略的勝利へと変換します。", "comp": ["ISTJ", "ISFJ"], "incomp": ["INFJ", "INFP"]}
    },
    "ESFP": {
        "en": {"name": "The Entertainer", "desc": "Magnetic real-time experience architects who transform any project into an immersive event. Unmatched in sensory observation, they utilize deep showmanship and emotional resonance to instantly melt friction and motivate mass collaboration.", "comp": ["ISTJ", "ISFJ"], "incomp": ["INTJ", "INFJ"]},
        "ja": {"name": "エンターテイナー", "desc": "あらゆるプロジェクトを没入型イベントへと変貌させる、磁気のように人を惹きつける体験の設計者。感覚的観察力において右に出る者はなく、卓越したショーマンシップと感情的共鳴を利用して、組織の摩擦を一瞬で溶かし、大規模な協働を促します。", "comp": ["ISTJ", "ISFJ"], "incomp": ["INTJ", "INFJ"]}
    }
}

# Questions Database
QUESTIONS = [
    {"dim": "EI", "wt": 1, "en": "You feel energized after spending time with a large group of people.", "ja": "大勢の人と一緒に過ごした後は、活力が湧いてくると感じる。"},
    {"dim": "SN", "wt": -1, "en": "You frequently find yourself day dreaming about abstract ideas or future scenarios.", "ja": "抽象的なアイデアや、将来の可能性についてよく空想する。"},
    {"dim": "TF", "wt": 1, "en": "Objective truth is more important than avoiding hurting someone's feelings.", "ja": "誰かの感情に配慮することよりも、客観的な事実や真実を伝える方が重要だと思う。"},
    {"dim": "JP", "wt": 1, "en": "You prefer having a detailed itinerary scheduled before traveling.", "ja": "旅行に行くときは、事前に詳細な予定（旅程）を決めておきたい。"},
    {"dim": "EI", "wt": -1, "en": "You prefer communicating via written text rather than spoken word when possible.", "ja": "可能な限り、直接話すよりもテキスト（メールやチャット）で伝える方が好ましい。"},
    {"dim": "SN", "wt": 1, "en": "You focus heavily on facts and present details rather than theoretical meanings.", "ja": "理論的な意味を考えるより、現在の具体的な事実や詳細に目が行く。"},
    {"dim": "TF", "wt": -1, "en": "You naturally empathize deeply with people, even if you disagree with their actions.", "ja": "他人の行動に納得できなくても、相手の気持ちには深く共感してしまう。"},
    {"dim": "JP", "wt": -1, "en": "You work best under spontaneous bursts of energy rather than highly structured timelines.", "ja": "きっちり管理された予定よりも、その場の突発的な集中力で作業を進める方が得意だ。"},
    # Extra questions for elaborate mode
    {"dim": "EI", "wt": 1, "en": "You are usually the one initiating conversations at social events.", "ja": "社交的なイベントでは、自分から他人に話しかけることが多い。"},
    {"dim": "SN", "wt": -1, "en": "You prefer looking at patterns and overarching trends over individual data points.", "ja": "個別のデータを見るよりも、そこにあるパターンや全体の潮流を見つけるのが好きだ。"},
    {"dim": "TF", "wt": 1, "en": "In disagreements, logic should prevail entirely over emotional arguments.", "ja": "議論や対立が起きた場合、感情論ではなく論理的な正しさが優先されるべきだ。"},
    {"dim": "JP", "wt": 1, "en": "You feel unsettled if your room or workspace is cluttered and disorganized.", "ja": "部屋や作業スペースが散らかっていると、心が落ち着かなくなる。"},
    {"dim": "EI", "wt": -1, "en": "After a stressful week, you look forward to staying home and recharging alone.", "ja": "ストレスの多い1週間が終わった後は、家で1人で静かにリフレッシュしたい。"},
    {"dim": "SN", "wt": 1, "en": "You appreciate structured processes that rely on proven, traditional methods.", "ja": "実証されている伝統的な手法や、標準化された手順を好む。"},
    {"dim": "TF", "wt": -1, "en": "When a friend is upset, your first instinct is to support them emotionally, not fix their problem.", "ja": "友人が落ち込んでいる時、問題を解決するよりまず先に情緒的に寄り添おうとする。"},
    {"dim": "JP", "wt": -1, "en": "You prefer keeping your options open for as long as possible instead of making final decisions.", "ja": "決定を急ぐよりも、できるだけ長い間選択肢をオープンにしておきたい。"},
    {"dim": "EI", "wt": 1, "en": "You think aloud rather than formulating ideas completely in your head first.", "ja": "頭の中で考えを完全にまとめるよりも、声に出して話しながら考えることが多い。"},
    {"dim": "SN", "wt": -1, "en": "You find yourself drawn to conceptual art, symbolism, or layered metaphors.", "ja": "概念的なアート、シンボリズム、あるいは幾重にも解釈できる比喩表現に惹かれる。"},
    {"dim": "TF", "wt": 1, "en": "Efficiency and task completion matter more to you than maintaining interpersonal group harmony.", "ja": "グループの和を保つことよりも、業務の効率やタスクの完了の方が重要である。"},
    {"dim": "JP", "wt": 1, "en": "You feel satisfaction when checklists are fully ticked off and projects are closed.", "ja": "チェックリストが全て埋まり、プロジェクトが完全にクローズした時に達成感を感じる。"},
    {"dim": "EI", "wt": -1, "en": "Being around large groups for long durations leaves you physically drained.", "ja": "大人数のグループに長時間いると、体力的・精神的にひどく消耗してしまう。"},
    {"dim": "SN", "wt": 1, "en": "You are deeply realistic and focus more on practical execution than lofty visions.", "ja": "現実主義者であり、崇高なビジョンを語るよりも実用的な実行力を重視する。"},
    {"dim": "TF", "wt": -1, "en": "You prioritize how decisions will affect human morale over pure mathematical utility.", "ja": "純粋な数値上のメリットよりも、その決定が人々のモチベーションにどう影響するかを優先する。"},
    {"dim": "JP", "wt": -1, "en": "You view structural schedules as confining rather than liberating.", "ja": "ガチガチのスケジュールを決められると、安心するよりも窮屈だと感じる。"}
]

# --------------------------------------------------
# APP STRUCTURING
# --------------------------------------------------
st.set_page_config(page_title="Advanced MBPT Engine", layout="centered")

# Language Selection Sidebar
selected_lang_name = st.sidebar.selectbox("Language / 言語", list(LANGUAGES.keys()))
text = LANGUAGES[selected_lang_name]
lang_key = "en" if selected_lang_name == "English" else "ja"

st.title(text["title"])
st.write(text["subtitle"])
st.markdown("---")

# Setup Depth Options
test_depth = st.radio(text["test_type"], [text["quick"], text["elaborate"]])
num_questions = 8 if test_depth == text["quick"] else 24
active_questions = QUESTIONS[:num_questions]

st.info(text["q_intro"])

# Dynamic Form Handling
scores = {"EI": 0, "SN": 0, "TF": 0, "JP": 0}

options_label = ["Strongly Agree", "Agree", "Neutral", "Disagree", "Strongly Disagree"] if lang_key == "en" else ["非常に当てはまる", "当てはまる", "どちらとも言えない", "あまり当てはまらない", "全く当てはまらない"]
options_val = [2, 1, 0, -1, -2]

for i, q in enumerate(active_questions):
    st.markdown(f"**Q{i+1}: {q[lang_key]}**")
    choice = st.radio("", options_label, index=2, key=f"q_{i}", horizontal=True)
    val = options_val[options_label.index(choice)]
    scores[q["dim"]] += (val * q["wt"])
    st.markdown("<br>", unsafe_allow_html=True)

# --------------------------------------------------
# ANALYSIS ENGINE
# --------------------------------------------------
if st.button(text["submit"], type="primary"):
    e_i = "E" if scores["EI"] >= 0 else "I"
    s_n = "S" if scores["SN"] >= 0 else "N"
    t_f = "T" if scores["TF"] >= 0 else "F"
    j_p = "J" if scores["JP"] >= 0 else "P"
    
    result_type = f"{e_i}{s_n}{t_f}{j_p}"
    profile = TYPE_DATA[result_type][lang_key]
    
    st.markdown("---")
    st.header(f"{text['result_title']}: **{result_type}** — *{profile['name']}*")
    
    # Visual Breakdown Indicators
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("E/I Spectrum", "Extravert" if e_i=="E" else "Introvert", f"Net: {scores['EI']}")
    col2.metric("S/N Spectrum", "Sensing" if s_n=="S" else "Intuition", f"Net: {scores['SN']}")
    col3.metric("T/F Spectrum", "Thinking" if t_f=="T" else "Feeling", f"Net: {scores['TF']}")
    col4.metric("J/P Spectrum", "Judging" if j_p=="J" else "Perceiving", f"Net: {scores['JP']}")

    st.markdown("---")
    st.subheader(text["description_lbl"])
    st.write(profile["desc"])
    
    st.markdown("### Dimension Overview")
    st.write(f"* **{e_i}**: {text['dimensions'][e_i]}")
    st.write(f"* **{s_n}**: {text['dimensions'][s_n]}")
    st.write(f"* **{t_f}**: {text['dimensions'][t_f]}")
    st.write(f"* **{j_p}**: {text['dimensions'][j_p]}")

    # Compatibility Sections
    st.markdown("---")
    st.subheader(text["comp_lbl"])
    
    comp_col1, comp_col2 = st.columns(2)
    with comp_col1:
        st.success(f"💚 {text['compatible']}")
        for c in profile["comp"]:
            st.write(f"**{c}** ({TYPE_DATA[c][lang_key]['name']})")
            
    with comp_col2:
        st.error(f"⚠️ {text['incompatible']}")
        for inc in profile["incomp"]:
            st.write(f"**{inc}** ({TYPE_DATA[inc][lang_key]['name']})")

    # --------------------------------------------------
    # QUANTITATIVE RANKING SYSTEM FOR ALL 15 TYPES
    # --------------------------------------------------
    st.markdown("---")
    st.subheader(text["ranking_lbl"])
    st.markdown(text["match_desc"])
    
    ranking_data = []
    
    # Advanced Cognitive Synergy Match Engine
    for other_type in TYPE_DATA.keys():
        if other_type == result_type:
            continue
            
        # 1. Base Letter Overlap (Max 40 points)
        matching_letters = sum(1 for char1, char2 in zip(result_type, other_type) if char1 == char2)
        base_score = matching_letters * 10
        
        # 2. Psychological Synergy Modifiers (Max 55 points)
        synergy_bonus = 0
        
        if other_type in profile["comp"]:
            synergy_bonus += 55
        elif other_type in profile["incomp"]:
            synergy_bonus -= 25
        elif result_type[1:3] == other_type[1:3]:
            synergy_bonus += 20
            
        score = base_score + synergy_bonus
        score = max(5, min(99, score))
        
        ranking_data.append({
            "type": other_type,
            "archetype": TYPE_DATA[other_type][lang_key]['name'],
            "score": score,
            "desc": TYPE_DATA[other_type][lang_key]['desc']
        })
        
    df_rank = pd.DataFrame(ranking_data).sort_values(by="score", ascending=False).reset_index(drop=True)
    
    # Building HTML rows cleanly
    html_rows = ""
    for idx, row in df_rank.iterrows():
        html_rows += f"""
        <tr>
            <td style="padding: 10px; border-bottom: 1px solid #e6e6e6; font-weight: bold;">{row['type']}</td>
            <td style="padding: 10px; border-bottom: 1px solid #e6e6e6; color: #1f77b4; cursor: help;" title="{row['desc']}">
                <span>✨ {row['archetype']}</span>
            </td>
            <td style="padding: 10px; border-bottom: 1px solid #e6e6e6; text-align: right; font-weight: bold; color: #2ca02c;">{row['score']}%</td>
        </tr>
        """
        
    # Full styled interactive matrix layout wrapped inside a single template string
    table_html = f"""
    <div style="overflow-x: auto;">
        <table style="width: 100%; border-collapse: collapse; text-align: left; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; font-size: 14px; color: #31333F;">
            <thead>
                <tr style="background-color: #f0f2f6;">
                    <th style="padding: 12px 10px; border-bottom: 2px solid #ccc; font-weight: 600;">{text['type_col']}</th>
                    <th style="padding: 12px 10px; border-bottom: 2px solid #ccc; font-weight: 600;">{text['archetype_col']}</th>
                    <th style="padding: 12px 10px; border-bottom: 2px solid #ccc; text-align: right; font-weight: 600;">{text['score_col']}</th>
                </tr>
            </thead>
            <tbody>
                {html_rows}
            </tbody>
        </table>
    </div>
    """
    
    # Calculate exact dynamic viewport height (Header + 15 content rows * row height)
    calculated_height = int((1 + len(df_rank)) * 42 + 20)
    
    # Safe isolation component canvas injection rendering completely flat
    st.components.v1.html(table_html, height=calculated_height, scrolling=False)