
import streamlit as st
import pandas as pd

# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="ImpulseCheck",
    page_icon="🛍️",
    layout="centered"
)

# -----------------------------------------
# CUSTOM STYLING
# -----------------------------------------

st.markdown("""
<style>
    .main {
        background-color: #F7F9FC;
    }

    .block-container {
        max-width: 850px;
        padding-top: 2rem;
    }

    .hero {
        background: linear-gradient(135deg, #142B46, #315C85);
        padding: 35px;
        border-radius: 18px;
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
        font-size: 38px;
    }

    .hero p {
        color: #DCE8F5;
        font-size: 16px;
    }

    .section-title {
        color: #183653;
        font-weight: 700;
    }

    .result-card {
        background-color: #EAF1F8;
        padding: 20px;
        border-radius: 14px;
        margin-bottom: 15px;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------------------
# QUESTIONNAIRE DATA
# -----------------------------------------

questions = {
    "Limited Quantity Cues": [
        "I felt that the product might become unavailable if I did not purchase it soon.",
        "The limited availability of the product made me more interested in buying it.",
        "I felt pressured by the possibility that the product would sell out."
    ],

    "Limited Time Cues": [
        "I noticed offers that were available for only a limited time.",
        "I felt that I needed to make my purchase decision quickly.",
        "The possibility of missing a promotion made me consider buying sooner."
    ],

    "Social Proof Cues": [
        "Seeing positive reviews or ratings influenced my interest in the product.",
        "Seeing other people purchase or recommend the product made me more interested in buying it.",
        "The popularity of the product influenced my purchasing decision."
    ],

    "Trait-FOMO": [
        "I often worry that I might miss out on good opportunities.",
        "I feel uncomfortable when other people get opportunities that I do not.",
        "I sometimes feel that I need to act quickly to avoid missing out."
    ],

    "State-FOMO": [
        "During this shopping experience, I worried that I might miss a good opportunity.",
        "I felt that I might regret not purchasing the product.",
        "I was concerned that the offer or opportunity might disappear before I decided."
    ],

    "Consumer Self-Control": [
        "I was able to control my desire to purchase products.",
        "I considered whether I really needed the product before purchasing it.",
        "I could resist buying something even when I strongly wanted it."
    ],

    "Price Consciousness": [
        "I paid close attention to the price of the product.",
        "I compared prices before making my purchasing decision.",
        "Getting good value for money was important to me."
    ],

    "BNPL Purchase Facilitation": [
        "The availability of buy-now-pay-later options made purchasing feel easier.",
        "Being able to delay payment made me more comfortable with the purchase.",
        "The availability of instalment payments influenced my purchasing decision."
    ],

    "Perceived Ease of Use": [
        "I found it easy to find the product I wanted.",
        "The online shopping process was straightforward.",
        "Completing the purchase required little effort."
    ],

    "Impulse Buying": [
        "I purchased a product that I had not originally planned to buy.",
        "I made a purchase spontaneously.",
        "I bought something because I suddenly felt the urge to have it.",
        "I made a purchase without carefully considering whether I needed the product.",
        "My decision to purchase was influenced by an immediate desire."
    ]
}

predictor_constructs = [
    "Limited Quantity Cues",
    "Limited Time Cues",
    "Social Proof Cues",
    "Trait-FOMO",
    "State-FOMO",
    "Consumer Self-Control",
    "Price Consciousness",
    "BNPL Purchase Facilitation",
    "Perceived Ease of Use"
]


# -----------------------------------------
# SESSION STATE
# -----------------------------------------

if "submitted" not in st.session_state:
    st.session_state.submitted = False


# -----------------------------------------
# HEADER
# -----------------------------------------

st.markdown("""
<div class="hero">
    <h1>🛍️ ImpulseCheck</h1>
    <p>Understand the factors influencing your
    unplanned online shopping decisions.</p>
    <p>Take a moment to reflect on your most
    recent online shopping experience.</p>
</div>
""", unsafe_allow_html=True)


# -----------------------------------------
# RESULTS PAGE
# -----------------------------------------

if st.session_state.submitted:

    st.title("Your Assessment Results")

    scores = st.session_state.scores
    outcome = st.session_state.outcome

    st.markdown("### Your reported impulse-buying score")

    st.metric(
        label="Average response (1–7)",
        value=f"{outcome:.2f} / 7"
    )

    st.caption(
        "This is your self-reported score, not an ML prediction "
        "or a validated risk classification."
    )

    st.divider()

    st.markdown("### Your psychological factor scores")

    chart_data = pd.DataFrame({
        "Construct": list(scores.keys()),
        "Score": list(scores.values())
    }).set_index("Construct")

    st.bar_chart(chart_data)

    st.markdown("### Detailed scores")

    for construct, score in scores.items():
        st.write(f"**{construct}: {score:.2f} / 7**")
        st.progress(min(score / 7, 1.0))

    st.divider()

    st.markdown("### A moment to reflect")

    highest = max(scores, key=scores.get)

    reflections = {
        "Limited Quantity Cues":
            "Product scarcity may have influenced your shopping experience. Consider whether you would still have purchased the product without the limited availability message.",

        "Limited Time Cues":
            "Time-limited promotions may have influenced your decision. Consider whether taking more time would have changed your choice.",

        "Social Proof Cues":
            "Other people's opinions or purchasing behaviour may have influenced you. Consider how much the product appealed to you independently.",

        "Trait-FOMO":
            "Your responses suggest that fear of missing opportunities may be relevant to your shopping decisions.",

        "State-FOMO":
            "Fear of missing a particular shopping opportunity may have influenced your recent experience.",

        "Consumer Self-Control":
            "Your responses indicate that self-control is an important factor to reflect on when making online purchases.",

        "Price Consciousness":
            "Price and perceived value appear relevant to your purchasing decisions. Consider whether the price matched your actual needs.",

        "BNPL Purchase Facilitation":
            "Deferred payment options may have influenced how easy the purchase felt.",

        "Perceived Ease of Use":
            "The convenience of online shopping may have shaped your purchasing experience.",

    }

    st.info(reflections.get(highest, "Reflect on the factors influencing your purchase."))

    st.caption(
        "This assessment is intended for self-reflection. "
        "It does not diagnose behaviour or establish causation."
    )

    if st.button("Start a New Assessment", use_container_width=True):
        st.session_state.submitted = False
        st.rerun()


# -----------------------------------------
# QUESTIONNAIRE PAGE
# -----------------------------------------

else:

    st.title("Your Shopping Experience")

    st.write(
        "Please answer based on your most recent online shopping "
        "experience that resulted in a purchase."
    )

    with st.form("impulse_questionnaire"):

        # Shopping context

        st.subheader("1. Shopping Context")

        recent_purchase = st.radio(
            "Have you made an online purchase in the past 30 days?",
            ["Yes", "No"]
        )

        platform = st.selectbox(
            "Which type of platform did you use?",
            [
                "E-commerce marketplace",
                "Social commerce platform",
                "Online brand store",
                "Other online store"
            ]
        )

        purchase_plan = st.radio(
            "Was your purchase planned before you started shopping?",
            [
                "Yes, I had already decided to buy it.",
                "I had considered buying it.",
                "No, I decided while shopping."
            ]
        )

        st.divider()

        # BNPL applicability

        st.subheader("2. Payment Experience")

        bnpl_used = st.radio(
            "Did you encounter a buy-now-pay-later or instalment payment option?",
            ["Yes", "No", "I'm not sure"]
        )

        st.divider()

        # Likert scale

        st.subheader("3. Psychological Factors")

        st.write(
            "Rate each statement according to how much you agree."
        )

        st.caption(
            "1 = Strongly disagree | 7 = Strongly agree"
        )

        answers = {}

        for construct in predictor_constructs:

            st.markdown(f"### {construct}")

            if (
                construct == "BNPL Purchase Facilitation"
                and bnpl_used != "Yes"
            ):
                st.info(
                    "Skipped because you did not encounter "
                    "a BNPL or instalment payment option."
                )
                continue

            for i, question in enumerate(questions[construct]):

                answers[f"{construct}_{i+1}"] = st.select_slider(
                    question,
                    options=[1, 2, 3, 4, 5, 6, 7],
                    value=4,
                    key=f"{construct}_{i+1}"
                )

            st.divider()

        # Outcome

        st.subheader("4. Impulse Buying Behaviour")

        st.write(
            "Think about your purchasing decision during this experience."
        )

        outcome_answers = []

        for i, question in enumerate(questions["Impulse Buying"]):

            answer = st.select_slider(
                question,
                options=[1, 2, 3, 4, 5, 6, 7],
                value=4,
                key=f"outcome_{i+1}"
            )

            outcome_answers.append(answer)

        st.divider()

        submitted = st.form_submit_button(
            "Submit Assessment",
            use_container_width=True
        )

    # -----------------------------------------
    # PROCESS ANSWERS
    # -----------------------------------------

    if submitted:

        if recent_purchase == "No":

            st.error(
                "Please complete this assessment after a recent "
                "online purchase within the past 30 days."
            )

        else:

            scores = {}

            for construct in predictor_constructs:

                if (
                    construct == "BNPL Purchase Facilitation"
                    and bnpl_used != "Yes"
                ):
                    continue

                construct_answers = [
                    answers[f"{construct}_{i+1}"]
                    for i in range(len(questions[construct]))
                ]

                scores[construct] = sum(
                    construct_answers
                ) / len(construct_answers)

            outcome_score = sum(outcome_answers) / len(outcome_answers)

            st.session_state.scores = scores
            st.session_state.outcome = outcome_score
            st.session_state.submitted = True

            st.rerun()
