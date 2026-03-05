# yt-retriever

A command-line tool that fetches the full verbatim transcript of a YouTube video and saves it as a Markdown file.

## Setup

**Requirements:** Python 3.10+

1. Clone the repository and enter the directory:

   ```bash
   git clone https://github.com/stellarex/yt-retriever.git
   cd yt-retriever
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install youtube-transcript-api
   ```

## Usage

```bash
python fetch_transcript.py <youtube-url> [-o OUTPUT]
```

**Arguments:**

| Argument | Description |
|---|---|
| `url` | YouTube video URL or bare video ID |
| `-o`, `--output` | Output file path (default: `<video_id>.md` in current directory) |

**Examples:**

```bash
# Save transcript to dQw4w9WgXcQ.md
python fetch_transcript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Save transcript to a custom path
python fetch_transcript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ -o rickroll.md

# Also works with shortened URLs and bare video IDs
python fetch_transcript.py https://youtu.be/dQw4w9WgXcQ
python fetch_transcript.py dQw4w9WgXcQ
```

## Output format

The transcript is saved as a `.md` file with a header containing the video URL, ID, and language, followed by the full verbatim transcript text.

```
# YouTube Transcript

**URL:** https://www.youtube.com/watch?v=dQw4w9WgXcQ
**Video ID:** `dQw4w9WgXcQ`
**Language:** English

---

...transcript text...
```

Manually created captions are preferred over auto-generated ones when available.
