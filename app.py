import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
import tempfile
import pymupdf
from zipfile import ZipFile
from typing import TypedDict, Annotated, Optional
import docx
import pandas as pd


st.set_page_config(page_title="📄 Resumes to CSV 𝄜",
                   page_icon='📄 -> 𝄜',
                   layout='wide')

st.markdown("""
<style>
.hero {
    background: linear-gradient(135deg, #4e54c8, #8f94fb);
    padding: 35px;
    border-radius: 12px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 42px;
}
.hero p {
    font-size: 18px;
}
</style>

<div class="hero">
    <h1>📄 Resume to CSV Extractor</h1>
    <p>Upload bulk resumes as a ZIP file and extract structured data instantly</p>
</div>
""", unsafe_allow_html=True)


load_dotenv()

api_key = os.getenv("gemini") or os.getenv("GOOGLE_API_KEY")
if not api_key:
    try:
        api_key = st.secrets.get("gemini") or st.secrets.get("GOOGLE_API_KEY")
    except Exception:
        api_key = None

if not api_key:
    st.error("Missing Gemini API key. Set `gemini` in `.env` or Streamlit Secrets.")
    st.stop()

os.environ["GOOGLE_API_KEY"] = api_key

with st.container():
    st.markdown("### 📤 Upload Resumes")
    st.info("Upload a ZIP file containing PDF or DOCX resumes")

    zip_file = st.file_uploader(
        label="",
        type=["zip"]
    )


class ResumeExtract(TypedDict):
    Name:Annotated[str, "Return the Name mentioned in the Resume text."]
    Email:Annotated[str, "Return the EmailID of the person in the resume text if there is no Email Provided then return NA"]
    Phone_Number:Annotated[int, "Return the 10 digit Phone Number given in the Resume Text"]
    Summary:Annotated[str, "Give an Brief 10 to 20 words summary of the Resume text given."]
    Skills:Annotated[list[str], "Mention the Skills Given in the Resume Text."]
    Experience:Optional[int]
    Links:Annotated[list[str], 'If any Social or professional Media links are available in the text return me those links.']

model = ChatGoogleGenerativeAI(
                                model='gemini-3-flash-preview',
                                temperature=0.4
                               )

final_model = model.with_structured_output(ResumeExtract)

results = []

with st.spinner('loading....'):
    if zip_file:
        name = zip_file.name.lower()

        if not name.endswith('.zip'):
            st.error("Please upload the resumes in a ZIP format.")
            st.stop()

        with tempfile.TemporaryDirectory() as tmpdir:
            with ZipFile(zip_file) as resumes:
                resumes.extractall(path=tmpdir)

            for root, _, files in os.walk(tmpdir):
                if "__MACOSX" in root:
                    continue

                for each in files:
                    if each.startswith("._"):
                        continue

                    file_path = os.path.join(root, each)
                    ends = each.lower()
                    resume_text = ""

                    if ends.endswith('.pdf'):
                        with pymupdf.open(filename=file_path) as pdf:
                            for page in pdf:
                                resume_text += page.get_text()

                    elif ends.endswith('.docx'):
                        doc = docx.Document(docx=file_path)
                        resume_text = "\n".join(p.text for p in doc.paragraphs)

                    if resume_text.strip():
                        response = final_model.invoke(resume_text)
                        results.append(response)

        if results:
            df = pd.DataFrame(results)
            st.dataframe(df)
            csv = df.to_csv(index=False)

            st.download_button(
                data=csv,
                label='Click to Download the CSV File',
                file_name="Data.csv",
                mime='text/csv',
            )
        else:
            st.warning("No PDF or DOCX resumes found in the uploaded ZIP file.")