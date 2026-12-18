
import streamlit as st
from google import genai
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
    
# NPI LOOKUP TOOL

import requests

st.divider()
st.header("🏥 US Healthcare NPI Lookup")

st.write(
    "Search public US healthcare provider records "
    "using the official CMS NPI Registry."
)

with st.form("npi_search_form"):

    search_type = st.radio(
        "Search by",
        ["Provider Name", "NPI Number"],
        horizontal=True
    )

    if search_type == "Provider Name":

        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        state = st.text_input(
            "State abbreviation (optional)",
            placeholder="Example: CA, NY, TX"
        )

    else:
        npi_number = st.text_input(
            "Enter 10-digit NPI Number"
        )

    search_button = st.form_submit_button(
        "🔍 Search NPI Registry"
    )

if search_button:

    params = {
        "version": "2.1",
        "limit": 10
    }

    if search_type == "Provider Name":

        if not first_name.strip() or not last_name.strip():
            st.warning("Please enter first name and last name.")

        else:
            params["first_name"] = first_name.strip()
            params["last_name"] = last_name.strip()

            if state.strip():
                params["state"] = state.strip().upper()

    else:

        number = npi_number.strip()

        if not number.isdigit() or len(number) != 10:
            st.warning("Please enter a valid 10-digit NPI number.")

        else:
            params["number"] = number

    should_search = (
        search_type == "NPI Number"
        and npi_number.strip().isdigit()
        and len(npi_number.strip()) == 10
    ) or (
        search_type == "Provider Name"
        and first_name.strip()
        and last_name.strip()
    )

    if should_search:

        with st.spinner("Searching official NPI records..."):

            try:
                response = requests.get(
                    "https://npiregistry.cms.hhs.gov/api/",
                    params=params,
                    timeout=20
                )

                response.raise_for_status()
                data = response.json()

                results = data.get("results", [])

                if results:

                    st.success(
                        f"Found {len(results)} matching records."
                    )

                    for item in results:

                        basic = item.get("basic", {})
                        number = item.get("number", "N/A")

                        provider_name = (
                            basic.get("name")
                            or (
                                str(basic.get("first_name", ""))
                                + " "
                                + str(basic.get("last_name", ""))
                            ).strip()
                            or "Name not available"
                        )

                        taxonomies = item.get("taxonomies", [])
                        addresses = item.get("addresses", [])

                        with st.expander(
                            f"{provider_name} | NPI: {number}"
                        ):

                            st.write("**Provider:**", provider_name)
                            st.write("**NPI Number:**", number)
                            st.write(
                                "**Provider Type:**",
                                item.get("enumeration_type", "N/A")
                            )

                            if basic.get("credential"):
                                st.write(
                                    "**Credential:**",
                                    basic.get("credential")
                                )

                            if taxonomies:
                                st.write("**Specialties:**")

                                for taxonomy in taxonomies:
                                    st.write(
                                        "- " + taxonomy.get(
                                            "desc", "Not available"
                                        )
                                    )

                            if addresses:
                                st.write("**Addresses:**")

                                for address in addresses:

                                    st.write(
                                        address.get("address_1", "")
                                    )

                                    st.write(
                                        address.get("city", "")
                                        + ", "
                                        + address.get("state", "")
                                        + " "
                                        + address.get("postal_code", "")
                                    )

                            st.markdown(
                                f"[View official NPI record]"
                                f"(https://npiregistry.cms.hhs.gov/"
                                f"provider-view/{number})"
                            )

                else:
                    st.info("No matching NPI records found.")

            except requests.exceptions.RequestException:
                st.error(
                    "Unable to connect to the NPI Registry. "
                    "Please try again later."
                )

            except (ValueError, KeyError):
                st.error("Unable to read registry results. Try again.")
                
st.caption(
    "Data source: CMS NPPES public registry. "
    "An NPI record does not establish current licensure, "
    "credentialing or insurance network participation."
)


# PROFESSIONAL SSN FORMAT VALIDATOR

import re

st.divider()

st.header("🔐 SSN Format Validator")

st.write(
    "Check the basic formatting of a US Social Security Number."
)

st.info(
    "Privacy first: Use fictional test numbers only. "
    "This tool does not verify identity, SSN issuance "
    "or database records."
)


with st.container(border=True):

    st.subheader("Enter Test Number")

    ssn_input = st.text_input(
        "Enter 9-digit test number",
        placeholder="123456789",
        max_chars=9,
        type="password"
    )

    check_button = st.button(
        "🔍 Check SSN Format",
        use_container_width=True
    )

    if not ssn_input.strip():

        st.warning("Please enter a test number.")

    else:

        # Accept only the standard 3-2-4 format
        format_valid = bool(
            re.fullmatch(
                r"\d{3}-\d{2}-\d{4}",
                ssn_input.strip()
            )
        )

        if format_valid:

            area = int(ssn_input[:3])
            group = int(ssn_input[4:6])
            serial = int(ssn_input[7:11])

            # Basic structural checks only
            area_valid = (
                area != 0
                and area != 666
                and area < 900
            )

            group_valid = group != 0
            serial_valid = serial != 0

            st.subheader("Validation Results")

            checks = [
                ("Number Format", format_valid),
                ("Area Number Structure", area_valid),
                ("Group Number Structure", group_valid),
                ("Serial Number Structure", serial_valid)
            ]

            for label, passed in checks:

                if passed:
                    st.success(f"✓ {label}: Passed")
                else:
                    st.error(f"✗ {label}: Failed")

            if all(passed for _, passed in checks):

                st.success("Basic format checks passed.")

            else:

                st.warning(
                    "The number failed one or more "
                    "basic structural checks."
                )

        else:

            st.error("Incorrect SSN format.")

            st.write(
                "Expected format: AAA-GG-SSSS "
                "(9 digits with hyphens)."
            )

        st.caption(
            "Area, group and serial checks are simplified "
            "structural checks, not official SSA validation. "
            "No database lookup or identity verification "
            "is performed."
        )

st.divider()

st.markdown(
    """
    **Important Privacy Notice**

    - Do not enter real Social Security Numbers.
    - Use fictional test values only.
    - No SSN database is searched.
    - This tool cannot confirm whether a number was issued.
    """
)

# AI EMAIL WRITER

st.divider()
st.header("✉️ AI Email Writer")

st.write(
    "Create professional emails in seconds "
    "with the help of AI."
)

try:
    api_key = st.secrets["GEMINI_API_KEY"]

    email_client = genai.Client(
        api_key=api_key
    )

except Exception as error:
    st.error("Gemini connection failed")
    st.code(str(error))

    with st.container(border=True):

        email_type = st.selectbox(
            "Choose Email Type",
            [
                "Job Application",
                "Business Email",
                "Follow-up Email",
                "Thank You Email",
                "General Professional Email"
            ]
        )

        tone = st.selectbox(
            "Choose Email Tone",
            [
                "Professional",
                "Friendly",
                "Formal",
                "Confident"
            ]
        )

        recipient = st.text_input(
            "Who is this email for?"
        )

        subject = st.text_input(
            "Email purpose or subject"
        )

        details = st.text_area(
            "What do you want to communicate?",
            placeholder="Write your main points here..."
        )

        generate_email = st.button(
            "✨ Generate Email",
            use_container_width=True
        )

    if generate_email:

        if not details.strip() or not recipient.strip():

            st.warning(
                "Please enter the recipient and email details."
            )

        else:

            instructions = f"""
            You are a professional email writing assistant.

            Email type: {email_type}
            Tone: {tone}
            Recipient: {recipient}
            Subject: {subject}

            Main details:
            {details}

            Write a clear, polished and professional email.
            Include a suitable subject line and greeting.
            Do not invent facts or commitments.
            """

            with st.spinner("Writing your email..."):

                response = email_client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=instructions
                )

                st.subheader("Your Generated Email")
                st.text_area(
                    "Email Draft",
                    value=response.text,
                    height=300
                )


except Exception as error:

    st.error("Actual Gemini Error:")

    st.code(str(error))

    st.info(
        "Check API key, model availability "
        "and Google AI Studio permissions."
    )

