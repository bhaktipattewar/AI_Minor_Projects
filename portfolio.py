import streamlit as st

st.set_page_config(page_title="AI Project Portfolio", page_icon="🎓", layout="wide")

st.title(" AI Minor Project Portfolio")
st.markdown("---")

st.write("### Hello! I am a Final Year Computer Science Student.")
st.write("This dashboard contains all my minor projects completed for my Design Thinking and AI coursework.")

# Define your projects and their links
# IMPORTANT: Replace "YOUR_URL" with the actual link from your Streamlit Cloud dashboard
projects = {
    "Project 1: Image Classification": "https://imageclassifier3.streamlit.app/",
    "Project 2: AI Chatbot": "https://simplechatbot2.streamlit.app/",
    "Project 3: Sentiment Analysis": "https://sentimentanalysis4.streamlit.app/",
    "Project 4: AI Game Hub": "https://simplegameapp.streamlit.app/",
    "Project 5: Spam Email Detection": "https://emailspamdetector0.streamlit.app/",
    "Project 6: Movie Recommender": "https://basicrecommendersystem.streamlit.app/",
    "Project 7: Number Plate Recognition": "https://numberplaterecognisor.streamlit.app/"
}

cols = st.columns(2)
for i, (name, link) in enumerate(projects.items()):
    with cols[i % 2]:
        st.subheader(name)
        if link == "YOUR_URL":
            st.warning("Link not updated yet!")
        else:
            st.link_button(f"Launch {name}", link)
        st.markdown("---")

st.caption("Developed by Bhakti Pattewar | 2026 AI Minor Projects")