# importing required libraries
import streamlit as st
import time

from summarizer import generate_article
from article_gen import generate_website


# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="YouTube Content Summarizer",
    layout="wide"
)

# -------------------- HEADER --------------------
st.title("🎥 YouTube Content → Article + Website Generator")
st.markdown("Convert YouTube videos into structured articles and modern webpages.")


# -------------------- INPUT --------------------
url = st.text_input("🔗 Enter YouTube URL here...")


# -------------------- HELPER: VALIDATE URL --------------------
def is_valid_youtube_url(url: str) -> bool:
    return "youtube.com" in url or "youtu.be" in url


# -------------------- MAIN ACTION --------------------
if st.button("🚀 Generate", disabled=not url):

    # Validation
    if not url or url.strip() == "":
        st.warning("⚠️ Please enter a YouTube URL")

    elif not is_valid_youtube_url(url):
        st.error("❌ Invalid YouTube URL")

    else:
        try:
           # -------------------- ARTICLE GENERATION --------------------
            start_time = time.time()

            with st.spinner("⏳ Extracting transcript and generating article..."):
                article = generate_article(url)

            end_time = time.time()

            st.success("✅ Article Generated!")
            st.write(f"⏱️ Time taken: {round(end_time - start_time, 2)} seconds")

            # Display article
            st.subheader("📝 Generated Article")
            st.write(article)

            # -------------------- WEBSITE GENERATION --------------------
            with st.spinner("🌐 Generating webpage..."):
                html, css, js = generate_website(article)

            st.success("✅ Webpage Generated!")

            # -------------------- CODE TABS --------------------
            tab1, tab2, tab3 = st.tabs(["🌐 HTML", "🎨 CSS", "⚙️ JS"])

            with tab1:
                st.code(html, language="html")

            with tab2:
                st.code(css, language="css")

            with tab3:
                st.code(js, language="javascript")

            # -------------------- LIVE PREVIEW --------------------
            st.subheader("👀 Live Preview")

            full_page = f"""
            <style>{css}</style>
            {html}
            <script>{js}</script>
            """

            st.components.v1.html(full_page, height=600, scrolling=True)

            # -------------------- DOWNLOAD --------------------
            st.download_button(
                label="📥 Download Webpage",
                data=full_page,
                file_name="article.html",
                mime="text/html"
            )

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")