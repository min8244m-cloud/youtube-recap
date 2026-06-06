import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
import re

st.set_page_config(page_title="YouTube Recap", page_icon="🎥", layout="centered")
st.title("🎥 YouTube Recap & TXT Generator")
st.markdown("**URL ထည့်ရုံနဲ့ Transcript + Summary ရယူပါ**")

url = st.text_input("YouTube Link ထည့်ပါ", placeholder="https://www.youtube.com/watch?v=...")

if st.button("🚀 Generate Recap & TXT", type="primary", use_container_width=True):
    if url:
        try:
            # Video ID ထုတ်ယူ
            video_id_match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})", url)
            if not video_id_match:
                st.error("❌ YouTube URL မှန်ကန်အောင် ထည့်ပါ")
            else:
                video_id = video_id_match.group(1)
                
                with st.spinner("Transcript ရှာနေပါတယ်..."):
                    transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['my', 'en', 'zh-Hans'])
                    full_text = "\n\n".join([item['text'] for item in transcript_list])
                
                st.success("✅ အောင်မြင်ပါပြီ!")
                
                st.subheader("📝 Full Transcript")
                st.text_area("Transcript", full_text, height=450)
                
                # TXT Download
                st.download_button(
                    label="📥 TXT ဖိုင်ကို ဒေါင်းပါ",
                    data=full_text,
                    file_name=f"youtube_recap_{video_id}.txt",
                    mime="text/plain"
                )
                
                # Simple Recap
                st.subheader("🔥 Short Recap")
                words = full_text.split()
                summary = " ".join(words[:400]) + "..." if len(words) > 400 else full_text
                st.write(summary)
                
                st.info("AI နဲ့ ပိုကောင်းအောင် ချုံ့ချင်ရင် ဒီ Transcript ကို Grok သို့မဟုတ် ChatGPT မှာ ကူးပြီး မြန်မာလို recap လုပ်ခိုင်းပါ။")
                
        except Exception as e:
            st.error(f"❌ မအောင်မြင်ပါဘူး: {str(e)}")
            st.info("ဗီဒီယိုမှာ auto subtitle မရှိရင် မရပါဘူး။")
    else:
        st.warning("URL ထည့်ပေးပါ")

st.caption("Made with ❤️ for personal use | Streamlit Community Cloud")
