import os

import yt_dlp


def download_videos(urls, output_path="./downloads"):
    """
    Function to download a single YouTube video using yt-dlp
    """
    ydl_opts = {
        "format": "bestaudio/best",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "256",
            }
        ],
        "outtmpl": os.path.join("./downloads", "%(title)s.%(ext)s"),
    }

    # Create the downloads directory if it doesn't exist
    if not os.path.exists("./downloads"):
        os.makedirs("./downloads")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download(urls)
    except Exception as e:
        print(f"\nAn error occurred: {e}")


URLs = [
    "https://www.youtube.com/watch?v=t8bnhS1uRaU&list=RDt8bnhS1uRaU",  # Clamo Jesus
    "https://www.youtube.com/watch?v=PO0iG6mNXVs&list=RDPO0iG6mNXVs",  # Sonda-me
    "https://www.youtube.com/watch?v=PO0iG6mNXVs&list=RDPO0iG6mNXVs",  # Sonda-me (Marco Aurélio)
    "https://www.youtube.com/watch?v=n4wS8cUMZj4&list=RDn4wS8cUMZj4",  # Compromisso
    "https://youtu.be/iUHndLGc_S4?si=Pa5ddXZSI-ABuPk5",  # Em jesus amigo temos
    "https://youtu.be/zAVm7Sk5f5w?si=DVY-Gvr_aJJaGwdR",  # Deus é Deus
    "https://youtu.be/s5CdtoZPNXs?si=Rjf7V-TBHd-43gI6",  # brilha Jesus
    "https://youtu.be/9o-OKVE2eU4?si=PV3wBBVb38hH6Dkh",  # Autor da vida
    "https://youtu.be/wpaVArLhlvs?si=A-3cnrfedGZcFguZ",  # Reunimo-nos aqui
    "https://youtu.be/LDteyOatCmA?si=PZG-_JcleIeBY04r",  # Jesus meu guia é
]

download_videos(URLs)
