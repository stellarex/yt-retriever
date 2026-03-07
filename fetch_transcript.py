#!/usr/bin/env python3
"""Fetch the full transcript of a YouTube video and save it as a Markdown file."""

import argparse
import re
import sys
from pathlib import Path

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    NoTranscriptFound,
    TranscriptsDisabled,
    VideoUnavailable,
    CouldNotRetrieveTranscript,
)


def extract_video_id(url: str) -> str:
    """Extract the video ID from a YouTube URL."""
    patterns = [
        r"(?:v=|\/)([0-9A-Za-z_-]{11})(?:[&?\/]|$)",
        r"youtu\.be\/([0-9A-Za-z_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    # Accept bare video IDs too
    if re.fullmatch(r"[0-9A-Za-z_-]{11}", url):
        return url
    raise ValueError(f"Could not extract video ID from: {url}")


def fetch_transcript(video_id: str) -> tuple[str, list]:
    """Fetch transcript entries for a video, preferring manually created English ones."""
    api = YouTubeTranscriptApi()
    transcript_list = api.list(video_id)

    # Prefer manually created English transcripts, then auto-generated
    try:
        transcript = transcript_list.find_manually_created_transcript(["en", "en-US", "en-GB"])
    except NoTranscriptFound:
        transcript = transcript_list.find_generated_transcript(["en", "en-US", "en-GB"])

    return transcript.language, transcript.fetch()


def format_markdown(video_id: str, url: str, language: str, entries) -> str:
    """Format transcript entries into a Markdown document."""
    lines = [
        "# YouTube Transcript",
        "",
        f"**URL:** {url}  ",
        f"**Video ID:** `{video_id}`  ",
        f"**Language:** {language}",
        "",
        "---",
        "",
    ]

    segments = []
    for entry in entries:
        text = entry.text if hasattr(entry, "text") else entry["text"]
        text = " ".join(text.split())
        if text:
            segments.append(text)

    lines.append(" ".join(segments))
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(
        description="Fetch the full transcript of a YouTube video and save it as a .md file."
    )
    parser.add_argument("url", help="YouTube video URL or video ID")
    parser.add_argument(
        "-o", "--output",
        help="Output file path (default: <video_id>.md in current directory)",
    )
    args = parser.parse_args()

    try:
        video_id = extract_video_id(args.url)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    output_path = Path(args.output) if args.output else Path(f"{video_id}.md")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Fetching transcript for video: {video_id}")

    try:
        language, entries = fetch_transcript(video_id)
    except TranscriptsDisabled:
        print("Error: Transcripts are disabled for this video.", file=sys.stderr)
        sys.exit(1)
    except NoTranscriptFound:
        print("Error: No English transcript found for this video.", file=sys.stderr)
        sys.exit(1)
    except VideoUnavailable:
        print("Error: Video is unavailable.", file=sys.stderr)
        sys.exit(1)
    except CouldNotRetrieveTranscript as e:
        print(f"Error: Could not retrieve transcript: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    content = format_markdown(video_id, args.url, language, entries)
    output_path.write_text(content, encoding="utf-8")

    print(f"Transcript saved to: {output_path.resolve()}")
    print(f"Language: {language} | Segments: {len(entries)}")


if __name__ == "__main__":
    main()
