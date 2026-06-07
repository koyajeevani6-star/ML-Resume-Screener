import streamlit as st
import pdfplumber

# ----------------------------------
# Skill Extraction Function
# ----------------------------------

def extract_skills(text):

    text = text.lower()

    known_skills = [
        "python",
        "java",
        "sql",
        "machine learning",
        "deep learning",
        "data science",
        "data analysis",
        "artificial intelligence",
        "computer vision",
        "natural language processing",
        "tensorflow",
        "pytorch",
        "pandas",
        "numpy",
        "scikit-learn",
        "opencv",
        "keras",
        "matplotlib",
        "seaborn",
        "tableau",
        "power bi",
        "statistics",
        "data mining",
        "nlp",
        "aws",
        "azure",
        "git",
        "github"
    ]

    detected_skills = set()

    for skill in known_skills:
        if skill in text:
            detected_skills.add(skill)

    return detected_skills


# ----------------------------------
# Streamlit UI
# ----------------------------------

st.title("ML Resume Screening & Skill Gap Analyzer")

uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    resume_text = ""

    # Extract text from PDF

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                resume_text += text + "\n"

    st.success("Resume uploaded successfully!")

    job_description = st.text_area(
        "Paste Job Description Here",
        height=200
    )

    if st.button("Analyze Resume"):

        if job_description.strip() == "":

            st.warning(
                "Please enter a Job Description."
            )

        else:

            # ----------------------------------
            # Extract Skills
            # ----------------------------------

            resume_skills = extract_skills(
                resume_text
            )

            jd_skills = extract_skills(
                job_description
            )

            matched_skills = sorted(
                list(
                    resume_skills.intersection(
                        jd_skills
                    )
                )
            )

            missing_skills = sorted(
                list(
                    jd_skills - resume_skills
                )
            )

            # ----------------------------------
            # Skill Match Score
            # ----------------------------------

            if len(jd_skills) > 0:

                skill_match_score = round(
                    (
                        len(matched_skills)
                        / len(jd_skills)
                    ) * 100,
                    2
                )

            else:

                skill_match_score = 0

            st.subheader(
                "Skill Match Score"
            )

            st.success(
                f"{skill_match_score}%"
            )

            # ----------------------------------
            # Match Quality
            # ----------------------------------

            if skill_match_score >= 80:

                st.success(
                    "Excellent Match"
                )

            elif skill_match_score >= 60:

                st.info(
                    "Good Match"
                )

            elif skill_match_score >= 40:

                st.warning(
                    "Moderate Match"
                )

            else:

                st.error(
                    "Needs Improvement"
                )

            # ----------------------------------
            # Detected Job Skills
            # ----------------------------------

            st.subheader(
                "Detected Job Skills"
            )

            if jd_skills:

                for skill in sorted(
                    jd_skills
                ):
                    st.write(
                        f"• {skill}"
                    )

            else:

                st.write(
                    "No skills detected."
                )

            # ----------------------------------
            # Matching Skills
            # ----------------------------------

            st.subheader(
                "Matching Skills"
            )

            if matched_skills:

                for skill in matched_skills:

                    st.write(
                        f"✅ {skill}"
                    )

            else:

                st.write(
                    "No matching skills found."
                )

            # ----------------------------------
            # Missing Skills
            # ----------------------------------

            st.subheader(
                "Missing Skills"
            )

            if missing_skills:

                for skill in missing_skills:

                    st.write(
                        f"❌ {skill}"
                    )

            else:

                st.success(
                    "No missing skills found!"
                )

            # ----------------------------------
            # Recommendations
            # ----------------------------------

            st.subheader(
                "Recommendations"
            )

            if missing_skills:

                for skill in missing_skills:

                    st.write(
                        f"📘 Learn {skill}"
                    )

            else:

                st.success(
                    "Your resume already covers all required skills."
                )