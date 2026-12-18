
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
