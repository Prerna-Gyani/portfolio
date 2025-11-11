import streamlit as st

# Set page config
st.set_page_config(page_title="AI Developer Portfolio", page_icon="🤖", layout="wide")

# Custom CSS for styling (optional, for a polished look)
st.markdown("""
<style>
    .main {background-color: #f5f5f5;}
    .stButton>button {background-color: #4CAF50; color: white;}
    .stTextInput>div>div>input {border-radius: 5px;}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🤖 AI Developer Portfolio")
st.markdown("Welcome! I'm an AI enthusiast building intelligent systems. Explore my work below.")

# About Section
st.header("About Me")
st.markdown("""
I'm a passionate AI developer with expertise in machine learning, deep learning, and natural language processing. 
I specialize in creating models for real-world applications like chatbots, image recognition, and predictive analytics. 
When not coding, I enjoy reading AI research papers and contributing to open-source projects.
""")

# Skills Section
st.header("Skills")
skills = [
    "Python, TensorFlow, PyTorch",
    "Machine Learning & Deep Learning",
    "NLP (Hugging Face, BERT)",
    "Data Science (Pandas, NumPy, Scikit-learn)",
    "Web Development (Streamlit, Flask)",
    "Cloud Platforms (AWS, Google Cloud)"
]
st.markdown("**Key Technologies:**")
for skill in skills:
    st.markdown(f"- {skill}")

# Projects Section
st.header("Projects")
projects = [
    {
        "title": "Chatbot for Customer Support",
        "description": "Built a conversational AI using Rasa and BERT for intent classification. Reduced response time by 40%.",
        "link": "https://github.com/yourusername/chatbot-project"
    },
    {
        "title": "Image Classification Model",
        "description": "Developed a CNN model with 95% accuracy on CIFAR-10 dataset using PyTorch.",
        "link": "https://github.com/yourusername/image-classifier"
    },
    {
        "title": "Predictive Analytics Dashboard",
        "description": "Created an interactive Streamlit app for sales forecasting using time-series models.",
        "link": "https://github.com/yourusername/sales-dashboard"
    }
]

for project in projects:
    with st.expander(f"**{project['title']}**"):
        st.write(project["description"])
        st.markdown(f"[View on GitHub]({project['link']})")

# Experience Section
st.header("Experience")
experience = [
    {
        "role": "AI Engineer",
        "company": "Tech Innovations Inc.",
        "duration": "2022 - Present",
        "description": "Developed AI models for autonomous systems and led a team of 3 on NLP projects."
    },
    {
        "role": "Data Scientist",
        "company": "DataCorp",
        "duration": "2020 - 2022",
        "description": "Analyzed large datasets and built predictive models, improving accuracy by 25%."
    }
]

for exp in experience:
    st.subheader(f"{exp['role']} at {exp['company']}")
    st.markdown(f"**Duration:** {exp['duration']}")
    st.write(exp["description"])

# Contact Section
st.header("Contact Me")
st.markdown("Let's connect! Reach out for collaborations or opportunities.")
col1, col2 = st.columns(2)
with col1:
    st.markdown("**Email:** your.email@example.com")
    st.markdown("**LinkedIn:** [linkedin.com/in/yourprofile](https://linkedin.com/in/yourprofile)")
with col2:
    st.markdown("**GitHub:** [github.com/yourusername](https://github.com/yourusername)")
    st.markdown("**Twitter:** [@yourhandle](https://twitter.com/yourhandle)")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit @Prerna Gyanchandan. [Source Code](https://github.com/yourusername/portfolio)")
