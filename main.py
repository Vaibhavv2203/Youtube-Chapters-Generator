import streamlit as st
import re
import pandas as pd
from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai

# Configure Gemini API Key
GEMINI_API_KEY = "Your_gemini_api_key"
genai.configure(api_key=GEMINI_API_KEY)

# Function to extract video ID from YouTube URL
def get_video_id(video_url):
    regex = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(regex, video_url)
    return match.group(1) if match else None

# Function to extract transcript from YouTube
def extract_transcript(video_id):
    transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=["en", "en-GB"])
    for entry in transcript:
        minutes = int(entry["start"] // 60)
        seconds = int(entry["start"] % 60)
        entry["start"] = f"{minutes}:{seconds}"
    return transcript

# Function to generate dynamic chapters with short summaries
def generate_chapter_summaries(transcript):
    captions = [entry["text"] for entry in transcript]
    total_duration = len(transcript)
    num_chapters = min(6, max(3, total_duration // 50))  # Dynamically adjust chapters (3-6)

    prompt = f"""
    You are an AI that processes YouTube transcripts and segments them into logical chapters with timestamps. 
    - Generate between 3 to 6 chapters dynamically based on content flow.
    - Each chapter must have a start and end time.
    - Summaries should be at most 20 characters long.
    - Format:
        Chapter: (MM:SS) to (MM:SS) - Summary
    Transcript:
    {captions}
    """

    model = genai.GenerativeModel("models/gemini-2.0-flash-lite")
    response = model.generate_content(prompt)

    # Print response to debug
    print("Gemini Response:", response.text)  

    return response.text if response and response.text else None

# Streamlit UI
st.title("📺 YouTube Chapter Generator")
st.write("Enter a YouTube video link to generate **dynamic chapters with timestamps**!")

video_url = st.text_input("🔗 Enter YouTube URL:")
if video_url:
    video_id = get_video_id(video_url)
    
    if video_id:
        st.success("✅ Video ID extracted!")
        transcript = extract_transcript(video_id)
        chapters = generate_chapter_summaries(transcript)

        if chapters:
            # Extract chapter details using regex
            chapter_data = []
            for line in chapters.split("\n"):
                match = re.match(r"Chapter: \((\d+:\d+)\) to \((\d+:\d+)\) - (.+)", line)
                if match:
                    start_time, end_time, summary = match.groups()
                    chapter_data.append({"Start Time": start_time, "End Time": end_time, "Summary": summary})

            if chapter_data:
                df = pd.DataFrame(chapter_data)
                st.table(df)
            else:
                st.warning("⚠ No chapters found. AI may have formatted output incorrectly.")
        else:
            st.error("❌ AI response was empty. Try again.")
    else:
        st.error("❌ Invalid YouTube URL. Please check the link.")
