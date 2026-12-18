
import streamlit as st

st.set_page_config(
    page_title="Popular US Niches",
    page_icon="✨",
    layout="wide"
)

# Website styling
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}
.hero {
    padding: 35px 20px;
    background: linear-gradient(120deg, #172554, #2563eb);
    border-radius: 16px;
    color: white;
    text-align: center;
}
.hero h1 {
    color: white;
    font-size: 42px;
}
.hero p {
    color: #dbeafe;
    font-size: 17px;
}
.tool-card {
    background: white;
    padding: 20px;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    min-height: 145px;
}
.tool-card h3 {
    color: #1e293b;
}
.tool-card p {
    color: #64748b;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("✨ Popular US Niches")
st.caption("Your everyday toolkit — all in one place.")

st.markdown("""
<div class="hero">
    <h1>Smart Tools. One Destination.</h1>
    <p>Discover useful online tools for work,
    creativity and everyday tasks.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# Search
st.subheader("🔎 Find Your Tool")

search = st.text_input(
    "Search tools",
    placeholder="Example: Color Picker, NPI Lookup, Resume..."
)

# Tool directory
tools = [
    ("🎨", "Color Picker", "Choose and explore colors.", "Color Tools"),
    ("🌈", "Color Palette Generator", "Create beautiful color combinations.", "Color Tools"),
    ("🔄", "HEX to RGB Converter", "Convert color codes easily.", "Color Tools"),
    ("🧠", "Fun Personality Quiz", "Explore your fun personality style.", "Personality"),
    ("✨", "Creativity Quiz", "Discover your creative preferences.", "Personality"),
    ("🏥", "NPI Lookup", "Search public US healthcare provider records.", "Business"),
    ("🔢", "SSN Format Checker", "Check basic SSN formatting only.", "Business"),
    ("🤖", "AI Prompt Generator", "Generate professional AI prompts.", "AI Tools"),
    ("✍️", "AI Email Writer", "Draft professional emails.", "AI Tools"),
    ("📄", "Resume Builder", "Create a professional resume draft.", "AI Tools"),
    ("🎤", "Interview Coach", "Practice interview questions.", "AI Tools"),
    ("📝", "Blog Title Generator", "Generate creative blog titles.", "AI Tools"),
]

categories = [
    "All Tools",
    "Color Tools",
    "Personality",
    "Business",
    "AI Tools"
]

selected_category = st.selectbox(
    "Choose a category",
    categories
)

filtered_tools = []

for icon, name, description, category in tools:
    category_match = (
        selected_category == "All Tools"
        or category == selected_category
    )

    search_match = (
        search.lower() in name.lower()
        or search.lower() in description.lower()
    )

    if category_match and search_match:
        filtered_tools.append(
            (icon, name, description, category)
        )

st.subheader("🚀 Explore Our Tools")

if filtered_tools:
    columns = st.columns(3)

    for index, tool in enumerate(filtered_tools):
        icon, name, description, category = tool

        with columns[index % 3]:
            st.markdown(
                f"""
                <div class="tool-card">
                    <h3>{icon} {name}</h3>
                    <p>{description}</p>
                    <small>{category}</small>
                </div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "Explore Tool",
                key=f"tool_{index}_{name}",
                use_container_width=True
            ):
                st.session_state.selected_tool = name

else:
    st.info("No tools found. Try another search.")

# Tool selection feedback
if "selected_tool" in st.session_state:
    st.info(
        f"You selected: {st.session_state.selected_tool}. "
        "This tool will be added in our next development step."
    )

# Footer
st.divider()

st.markdown(
    """
    <center>
    <b>Popular US Niches</b><br>
    Useful tools. Simple solutions.<br>
    © 2026 Popular US Niches
    </center>
    """,
    unsafe_allow_html=True
)

# COLOR TOOLS SECTION

st.divider()
st.header("🎨 Color Tools")

color_tool = st.selectbox(
    "Select a Color Tool",
    [
        "Color Picker",
        "Color Palette Generator",
        "HEX to RGB Converter"
    ]
)

if color_tool == "Color Picker":

    st.subheader("Choose Your Favourite Color")

    selected_color = st.color_picker(
        "Pick a color",
        "#2563EB"
    )

    st.markdown(
        f"<div style='background:{selected_color};"
        "height:100px;border-radius:12px;'></div>",
        unsafe_allow_html=True
    )

    st.write("HEX Code:", selected_color)

    st.code(selected_color)

    if st.button("Copy HEX Code"):
        st.code(selected_color)


elif color_tool == "Color Palette Generator":

    import random

    st.subheader("🎨 Professional Color Palette Generator")

    st.write("Generate beautiful color combinations.")

    if "palette" not in st.session_state:
        st.session_state.palette = [
            "#{:06X}".format(random.randint(0, 0xFFFFFF))
            for _ in range(5)
        ]

    if st.button("🎨 Generate New Palette"):

        st.session_state.palette = [
            "#{:06X}".format(random.randint(0, 0xFFFFFF))
            for _ in range(5)
        ]

    columns = st.columns(5)

    for col, color in zip(columns, st.session_state.palette):

        with col:

            st.markdown(
                f"""
                <div style="
                    background:{color};
                    height:100px;
                    border-radius:12px;
                    border:1px solid #ddd;
                "></div>
                """,
                unsafe_allow_html=True
            )

            st.code(color)

            st.button(
                "Copy",
                key="copy_" + color
            )
            
# PERSONALITY TEST SECTION

st.divider()
st.header("🧠 Personality Test Center")

st.write(
    "Discover your fun personality style "
    "through a few simple questions!"
)

personality_questions = [
    {
        "question": "What do you enjoy most?",
        "options": {
            "Exploring new ideas": "Explorer",
            "Helping other people": "Helper",
            "Planning and organizing": "Planner",
            "Creating something new": "Creator"
        }
    },
    {
        "question": "How do you spend your free time?",
        "options": {
            "Learning something new": "Explorer",
            "Spending time with friends": "Helper",
            "Organizing my goals": "Planner",
            "Making art or content": "Creator"
        }
    },
    {
        "question": "Which describes you best?",
        "options": {
            "Curious and adventurous": "Explorer",
            "Kind and supportive": "Helper",
            "Focused and organized": "Planner",
            "Imaginative and creative": "Creator"
        }
    },
    {
        "question": "What motivates you?",
        "options": {
            "Discovering new things": "Explorer",
            "Making people happy": "Helper",
            "Achieving my goals": "Planner",
            "Expressing my ideas": "Creator"
        }
    },
    {
        "question": "Choose your ideal activity:",
        "options": {
            "Travel and exploration": "Explorer",
            "Community volunteering": "Helper",
            "Building a business plan": "Planner",
            "Designing something unique": "Creator"
        }
    }
]

with st.form("personality_form"):

    answers = []

    for index, question in enumerate(personality_questions):

        answer = st.radio(
            question["question"],
            list(question["options"].keys()),
            key=f"personality_{index}"
        )

        answers.append(
            question["options"][answer]
        )

    submitted = st.form_submit_button(
        "Discover My Personality"
    )

if submitted:

    scores = {
        "Explorer": 0,
        "Helper": 0,
        "Planner": 0,
        "Creator": 0
    }

    for answer in answers:
        scores[answer] += 1

    result = max(scores, key=scores.get)

    descriptions = {
        "Explorer": "You enjoy learning, discovering and trying new experiences.",
        "Helper": "You enjoy supporting others and building positive relationships.",
        "Planner": "You appreciate structure, goals and organized thinking.",
        "Creator": "You enjoy imagination, originality and creative expression."
    }

    st.success("Your Personality Result!")

    st.subheader("✨ " + result)

    st.write(descriptions[result])

    st.caption(
        "This is an entertainment quiz, not a "
        "scientifically validated personality assessment."
    )
    
# COLOR PERSONALITY QUIZ

st.divider()
st.header("🌈 Color Personality Quiz")

st.write(
    "Choose your favourite color and discover "
    "a fun personality interpretation!"
)

color_profiles = {
    "🔴 Red": (
        "Passionate & Energetic",
        "You enjoy excitement, bold ideas and taking initiative."
    ),
    "🔵 Blue": (
        "Calm & Thoughtful",
        "You appreciate peace, trust and meaningful connections."
    ),
    "🟢 Green": (
        "Balanced & Caring",
        "You value growth, harmony and a connection with nature."
    ),
    "🟡 Yellow": (
        "Optimistic & Cheerful",
        "You enjoy positivity, fun and exploring new possibilities."
    ),
    "🟣 Purple": (
        "Imaginative & Unique",
        "You appreciate creativity, originality and self-expression."
    ),
    "🟠 Orange": (
        "Adventurous & Social",
        "You enjoy new experiences, activity and social connections."
    )
}

selected = st.radio(
    "Choose your favourite color:",
    list(color_profiles.keys())
)

if st.button("Discover My Color Personality"):

    title, description = color_profiles[selected]

    st.success("Your Color Personality Result!")

    st.subheader(title)

    st.write(description)

    st.caption(
        "For entertainment only. Color preferences "
        "cannot scientifically determine personality."
    )


