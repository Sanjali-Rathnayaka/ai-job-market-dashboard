import streamlit as st
import pandas as pd
import plotly.express as px
import os
import ast
import base64
from collections import Counter

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="AI Job Market 2025",
    page_icon="🤖",
    layout="wide"
)

# ------------------ PATHS ------------------
BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

CLEANED_JOBS = os.path.join(DATA_DIR, "cleaned_jobs.csv")
JOBS_WITH_SKILLS = os.path.join(DATA_DIR, "cleaned_jobs_with_skills.csv")
BACKGROUND_IMAGE = os.path.join(
    ASSETS_DIR,
    "lighttoned-technology-details-blue-theme-ppt-background_1106493-50110.avif"
)

# ------------------ LOAD DATA ------------------
df = pd.read_csv(CLEANED_JOBS)
df.columns = [c.lower() for c in df.columns]

SKILLS = [
    "python", "java", "sql", "excel", "tableau",
    "machine learning", "deep learning", "nlp",
    "power bi", "r", "javascript", "html", "css"
]

if not os.path.exists(JOBS_WITH_SKILLS):
    df["skills"] = df["description"].apply(
        lambda x: [s for s in SKILLS if s in str(x).lower()]
    )
    df.to_csv(JOBS_WITH_SKILLS, index=False)
else:
    df = pd.read_csv(JOBS_WITH_SKILLS)
    df.columns = [c.lower() for c in df.columns]
    df["skills"] = df["skills"].apply(
        lambda x: ast.literal_eval(x) if pd.notnull(x) else []
    )

# ==============================
# 🔝 TOP NAVIGATION
# ==============================
menu = st.radio(
    "",
    [
        "🏠 Home",
        "🏢 Job Explorer",
        "📊 Skill Demand Analytics",
        "💰 Salary Insights",
        "🎓 Student Learning Roadmap"
    ],
    horizontal=True
)

page = menu.split(" ", 1)[1]

# =======================
# 🏠 HOME PAGE
# =======================
if page == "Home":

    with open(BACKGROUND_IMAGE, "rb") as img:
        encoded_img = base64.b64encode(img.read()).decode()

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap');

        .home {{
            background-image: url("data:image/avif;base64,{encoded_img}");
            height: calc(100vh - 100px);
            background-size: cover;
            background-position: center;
            display: flex;
            justify-content: center;
            align-items: center;
        }}

        .home-content {{
            background: rgba(255, 255, 255, 0.82);
            padding: 60px 80px;
            border-radius: 18px;
            text-align: center;
            font-family: 'Poppins', sans-serif;
            box-shadow: 0px 20px 40px rgba(0,0,0,0.2);
        }}

        .home-content h1 {{
            font-size: 56px;
            font-weight: 800;
            color: #0a2540;
            line-height: 1.3;
        }}

        .home-content p {{
            font-size: 20px;
            margin-top: 20px;
            color: #333;
        }}
        </style>

        <div class="home">
            <div class="home-content">
                <h1>
                    Global AI Job Market Trends<br> & Salary Insights – 2025
                </h1>
                <p>
                    Data-Driven Insights for Students, Job Seekers & Recruiters
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# =======================
# 🏢 JOB EXPLORER
# =======================
elif page == "Job Explorer":
    st.title("🏢 Job Explorer")

    col1, col2 = st.columns([1, 2])

    with col1:
        companies = sorted(df["company"].dropna().unique())
        selected_company = st.selectbox("🏢 Company", ["All"] + companies)

    with col2:
        selected_skills = st.multiselect("🧠 Skills", sorted(SKILLS))

    filtered_df = df.copy()

    if selected_company != "All":
        filtered_df = filtered_df[filtered_df["company"] == selected_company]

    if selected_skills:
        filtered_df = filtered_df[
            filtered_df["skills"].apply(lambda x: any(s in x for s in selected_skills))
        ]

    grouped = (
        filtered_df.groupby("company")["positionname"]
        .unique()
        .reset_index()
    )

    grouped["Job Roles"] = grouped["positionname"].apply(
        lambda x: ", ".join(sorted(x))
    )

    st.dataframe(
        grouped[["company", "Job Roles"]].rename(columns={"company": "Company"}),
        use_container_width=True
    )

# =======================
# 📊 SKILL DEMAND
# =======================
elif page == "Skill Demand Analytics":
    st.title("📊 Skill Demand Analytics")

    counter = Counter()
    for skills in df["skills"]:
        counter.update(skills)

    skill_df = (
        pd.DataFrame(counter.items(), columns=["Skill", "Demand"])
        .sort_values("Demand", ascending=False)
    )

    fig = px.bar(
        skill_df.head(15),
        x="Skill",
        y="Demand",
        text="Demand",
        color="Demand",
        color_continuous_scale="Oranges",
        title="🔥 Top In-Demand AI Skills"
    )

    fig.update_layout(title_x=0.5)
    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, use_container_width=True)

# =======================
# 💰 SALARY INSIGHTS
# =======================
elif page == "Salary Insights":
    st.title("💰 Salary Insights")

    rows = []
    for _, r in df.iterrows():
        if pd.notnull(r.get("salary_avg")):
            for s in r["skills"]:
                rows.append((s, r["salary_avg"]))

    salary_df = pd.DataFrame(rows, columns=["Skill", "Salary"])
    salary_df = (
        salary_df.groupby("Skill")["Salary"]
        .mean()
        .reset_index()
        .sort_values("Salary", ascending=False)
    )

    fig = px.bar(
        salary_df.head(10),
        y="Skill",
        x="Salary",
        orientation="h",
        text=salary_df.head(10)["Salary"].round(0),
        color="Salary",
        color_continuous_scale="Greens",
        title="💵 Highest Paying AI Skills"
    )

    fig.update_layout(title_x=0.5)
    fig.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")

    st.plotly_chart(fig, use_container_width=True)

# =======================
# 🎓 STUDENT ROADMAP
# =======================
elif page == "Student Learning Roadmap":
    st.title("🎓 Student Learning Roadmap")

    st.markdown("""
### 🚀 Phase 1 – Foundations
- Python  
- SQL  
- Statistics  

### 🧠 Phase 2 – Core Data Skills
- Pandas & NumPy  
- Data Analysis  
- Machine Learning  

### 🤖 Phase 3 – Advanced AI
- Deep Learning  
- NLP  
- Generative AI & LLMs  

### 🛠 Phase 4 – Industry Tools
- Power BI / Tableau  
- Cloud (AWS / Azure)  
- Spark / Databricks  
""")
