# YouTube Chapter Generator

An AI-powered YouTube transcript analysis system built using Streamlit and Google Gemini AI.

The application extracts transcripts from YouTube videos and automatically generates dynamic chapters with timestamps and concise summaries. It helps users quickly understand video structure and navigate long-form content efficiently.

---

## Features

- Extract YouTube video transcripts
- Automatic chapter generation
- Dynamic timestamp segmentation
- AI-generated short summaries
- Structured chapter table output
- Streamlit interactive interface
- Supports English transcripts
- AI-powered content flow analysis

---

## Tech Stack

- Python
- Streamlit
- Google Gemini AI
- Pandas
- YouTube Transcript API
- Regex

---

## Project Workflow

1. User enters a YouTube video URL.
2. The system extracts the video ID.
3. YouTube Transcript API fetches video captions.
4. Transcript data is processed and timestamped.
5. Gemini AI analyzes transcript flow and generates:
   - Logical chapters
   - Start and end timestamps
   - Short summaries
6. Results are displayed in a tabular format.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/youtube-chapter-generator.git
cd youtube-chapter-generator
