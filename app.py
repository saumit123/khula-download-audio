import streamlit as st
from src.downloader import download_audio
from src.config import DOWNLOAD_DIR
from src.utils import list_downloads

st.set_page_config(
    page_title="YouTube Audio Downloader",
    page_icon="🎵",
    layout="centered"
)

st.title("🎵 YouTube Audio Downloader")

st.write("KHULA DOWNLOAD KARO BC !!!")
st.write(
    "Paste one or more YouTube links (one per line). "
    "Downloads are saved as MP3 files."
)

urls = st.text_area(
    "YouTube URLs",
    height=180,
    placeholder="""https://youtu.be/xxxx

https://youtu.be/yyyy

https://youtu.be/zzzz"""
)

st.caption(
    "Cookies are loaded automatically from a local cookies.txt file or from the deployment environment."
)

download = st.button("Download")

if download:

    links = [
        url.strip()
        for url in urls.splitlines()
        if url.strip()
    ]

    if not links:
        st.error("Please enter at least one URL.")

    else:

        progress = st.progress(0)
        status = st.empty()

        total = len(links)

        for i, url in enumerate(links):

            status.write(f"Downloading {i+1}/{total}")

            try:
                title = download_audio(url, DOWNLOAD_DIR)
                st.success(f"Downloaded: {title}")

            except Exception as e:
                st.error(f"{url}\n\n{e}")

            progress.progress((i+1)/total)

        status.success("Finished!")

st.divider()

st.subheader("Downloaded Songs")

songs = list_downloads(DOWNLOAD_DIR)

if songs:

    for song in songs:

        with open(song, "rb") as f:
            st.download_button(
                label=f"⬇ {song.name}",
                data=f,
                file_name=song.name
            )

else:
    st.info("No downloads yet.")