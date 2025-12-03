import streamlit as st

st.set_page_config(page_title="Top 10 Cyber Threat News", layout="wide")
st.title("🛡️ Top 10 Cyber Security Threat Categories")

# ---------------- IMAGE LIST ----------------
images = [
    "https://tse4.mm.bing.net/th/id/OIP._TBbJIpFXkXX60zBoVuCyAHaE7?rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://tse2.mm.bing.net/th/id/OIP.IWC4RCpCgXQALZTUcbA-YgHaEK?rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://tse3.mm.bing.net/th/id/OIP.Aa4fQ4FIXqNE0u3e86DSTQHaE7?rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://tse1.mm.bing.net/th/id/OIP.xlrW6PdPMvynMl8pLG1PHQHaC5?rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://www.securityweek.com/wp-content/uploads/2023/10/cybersecurity-news.jpg",
    "https://cyberpedia.reasonlabs.com/IMG/malware%20traffic%20analysis.jpg",
    "https://tse1.mm.bing.net/th/id/OIP.LzuyAx8UKFFKKGUa0OZw8gHaDt?rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://th.bing.com/th/id/OSK.HEROO9QW1akP0oES5Qqz7E9b5CmeL_aBb1vIneZrxOMEG7I?w=472&h=280&c=1&rs=2&o=6&pid=SANGAM",
    "https://th.bing.com/th/id/OIP.cQ7o-ofxk7VAASUZCPnU3gHaEK?w=261&h=180&c=7&r=0&o=7&pid=1.7&rm=3",
    "https://www.paloaltonetworks.ca/content/dam/pan/en_US/images/cyberpedia/quantum-computings-threat-to-cybersecurity/video-thumbnail-cisos-guide-to-quantum-security-episode-2.jpg"
]

# ---------------- SAMPLE NEWS WITH LINKS ----------------
all_news = {
    "Malware Attacks": [
        {"title": f"Malware Attack - Latest Update {i}",
         "url": "https://google.com",
         "img": images[i-1]} for i in range(1, 11)
    ],
    "Ransomware": [
        {"title": f"Ransomware News {i}",
         "url": "https://google.com",
         "img": images[i-1]} for i in range(1, 11)
    ],
    "Data Breaches": [
        {"title": f"Data Breach {i}",
         "url": "https://google.com",
         "img": images[i-1]} for i in range(1, 10)
    ]
}

# ---------------- DISPLAY TOP 10 NEWS ----------------
for category, news_list in all_news.items():
    st.subheader(f"🔥 {category}")
    st.markdown("---")

    cols = st.columns(5)  # 5 cards per row

    for i, news in enumerate(news_list):
        col = cols[i % 5]  # place cards in grid

        with col:
            st.image(news["img"], use_column_width=True)
            st.markdown(
                f"""
                <div style='background:#111;padding:10px;border-radius:10px;margin-top:-10px'>
                    <a href='{news["url"]}' target='_blank' style='text-decoration:none;color:#00ccff;font-size:16px'>
                        ✔ {news["title"]}
                    </a>
                </div>
                """,
                unsafe_allow_html=True
            )
