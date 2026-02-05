"""
Study Notes - Weekly course notes and documentation
"""

import streamlit as st
import os
from pathlib import Path

st.set_page_config(page_title="Study Notes", layout="wide")

# Header
st.markdown("""
<h1 style="text-align: center;">📚 Study Notes</h1>
<p style="text-align: center; color: #666; font-size: 1.1rem;">
    Course notes, formulas, and exam prep materials
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# Get the notes directory
notes_dir = Path(__file__).parent.parent / "notes"
cheatsheets_dir = Path(__file__).parent.parent / "cheatsheets"

# Create tabs for Notes vs Cheatsheets
tab_notes, tab_cheatsheets = st.tabs(["📖 Weekly Notes", "📋 Cheatsheets"])

# =============================================================================
# TAB 1: Weekly Notes
# =============================================================================
with tab_notes:
    st.markdown("### 📖 Weekly Course Notes")
    st.markdown("Select a week to view the study notes and key concepts.")

    # Get all week files
    week_files = {}
    if notes_dir.exists():
        for file in sorted(notes_dir.glob("week_*.md")):
            # Extract week number from filename
            week_num = file.stem.replace("week_", "").lstrip("0")
            week_files[f"Week {week_num}"] = file

    if week_files:
        # Week selector
        col1, col2 = st.columns([1, 3])

        with col1:
            selected_week = st.selectbox(
                "📅 Select Week",
                options=list(week_files.keys()),
                index=0,
                key="week_selector"
            )

            st.markdown("---")
            st.markdown("**Available Weeks:**")
            for week in week_files.keys():
                if week == selected_week:
                    st.markdown(f"→ **{week}** ✓")
                else:
                    st.markdown(f"&nbsp;&nbsp;&nbsp;{week}")

        with col2:
            # Display selected week's content
            selected_file = week_files[selected_week]

            try:
                content = selected_file.read_text(encoding='utf-8')
                st.markdown(content)
            except Exception as e:
                st.error(f"Error reading file: {e}")
    else:
        st.info("No weekly notes found. Notes will appear here as they are added.")

    # Template section
    with st.expander("📝 Notes Template (for adding new weeks)"):
        template_file = notes_dir / "week_template.md"
        if template_file.exists():
            template_content = template_file.read_text(encoding='utf-8')
            st.code(template_content, language="markdown")
        else:
            st.markdown("""
            ```markdown
            # Week X: [Topic Name]

            ## Key Concepts
            - Concept 1: Your explanation in plain words
            - Concept 2: ...

            ## Formulas
            - Formula with explanation of each variable

            ## Python Connection
            - Link to which simulation demonstrates this concept

            ## Common Pitfalls
            - Mistakes to avoid

            ## Discussion Prep
            - 1 quantitative insight
            - 1 judgment/ethics insight
            ```
            """)

# =============================================================================
# TAB 2: Cheatsheets
# =============================================================================
with tab_cheatsheets:
    st.markdown("### 📋 Quick Reference Cheatsheets")
    st.markdown("Condensed reference materials for formulas and exam prep.")

    # Get cheatsheet files
    cheatsheet_files = {}
    if cheatsheets_dir.exists():
        for file in sorted(cheatsheets_dir.glob("*.md")):
            # Create display name from filename
            display_name = file.stem.replace("_", " ").title()
            cheatsheet_files[display_name] = file

    if cheatsheet_files:
        # Cheatsheet selector
        selected_sheet = st.selectbox(
            "📄 Select Cheatsheet",
            options=list(cheatsheet_files.keys()),
            index=0,
            key="cheatsheet_selector"
        )

        st.markdown("---")

        # Display selected cheatsheet
        selected_file = cheatsheet_files[selected_sheet]

        try:
            content = selected_file.read_text(encoding='utf-8')
            st.markdown(content)
        except Exception as e:
            st.error(f"Error reading file: {e}")
    else:
        st.info("No cheatsheets found. Cheatsheets will appear here as they are added.")

# Sidebar
st.sidebar.markdown("## 📚 Study Notes")
st.sidebar.markdown("""
Use this section to review:
- Weekly lecture notes
- Key formulas
- Exam prep materials

**Tips:**
- Notes link to relevant calculators
- Use cheatsheets for quick review
- Add your own notes to the `notes/` folder
""")

st.sidebar.markdown("---")
st.sidebar.markdown("##### File Locations")
st.sidebar.code(f"""
Notes: notes/week_XX.md
Cheatsheets: cheatsheets/
""")
