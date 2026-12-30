#!/usr/bin/env python3
"""Download a YouTube course playlist and write a transcript for each video.

Captions published with the video are saved as the transcript. If a video has
no captions, the script can transcribe the downloaded audio locally with
mlx-whisper or openai-whisper when that package is installed.

Personal offline copy of a course you already have access to. Output stays
in the local course directory.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    sys.exit(
        "Missing yt-dlp. From this folder run:\n"
        "  python3 -m venv .venv && .venv/bin/pip install -r requirements.txt"
    )

try:
    from youtube_transcript_api import YouTubeTranscriptApi
except ImportError:
    YouTubeTranscriptApi = None  # type: ignore[misc, assignment]


DEFAULT_URL = (
    "https://www.youtube.com/playlist?list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv"
)
ROOT = Path(__file__).resolve().parent
DEFAULT_OUT = ROOT / "course"
CAPTION_GAP = 4.0
_caption_not_before = 0.0
WHISPER_REPO = "mlx-community/whisper-large-v3-turbo"
WHISPER_PROMPT = (
    "CompTIA Security+ SY0-701 training by Professor Messer. "
    "Cybersecurity terms include encryption, authentication, malware, "
    "firewall, vulnerability, and risk management."
)


def find_tool(*candidates: str) -> str | None:
    for candidate in candidates:
        if not candidate:
            continue
        if Path(candidate).is_file():
            return candidate
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    return None


def find_ffmpeg() -> str | None:
    return find_tool("ffmpeg", "/opt/homebrew/bin/ffmpeg", "/usr/local/bin/ffmpeg")


def find_node() -> str | None:
    return find_tool("node", "/opt/homebrew/bin/node", "/usr/local/bin/node")


def ydl_base(**extra: object) -> dict:
    options: dict = {"quiet": True, "no_warnings": True, "noprogress": True}
    node = find_node()
    if node:
        options["js_runtimes"] = {"node": {"path": node}}
    options.update(extra)
    return options


def safe_dirname(index: int, title: str) -> str:
    cleaned = re.sub(r"[\\/:*?\"<>|]+", "", title)
    cleaned = re.sub(r"\s+", " ", cleaned).strip().rstrip(".")
    if not cleaned:
        cleaned = "untitled"
    return f"{index:03d} - {cleaned[:90]}"


def format_timestamp(seconds: float) -> str:
    total = max(0, int(seconds))
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(path)


def list_playlist(url: str) -> tuple[str, list[dict]]:
    options = ydl_base(extract_flat="in_playlist", skip_download=True)
    with yt_dlp.YoutubeDL(options) as downloader:
        info = downloader.extract_info(url, download=False)
    if not info:
        raise RuntimeError(f"Could not read {url}")

    raw_entries = info.get("entries")
    if raw_entries is None:
        raw_entries = [info]

    entries: list[dict] = []
    for position, entry in enumerate(raw_entries, start=1):
        if not entry or not entry.get("id"):
            continue
        video_id = entry["id"]
        entries.append(
            {
                "index": int(entry.get("playlist_index") or position),
                "id": video_id,
                "title": (entry.get("title") or video_id).strip(),
                "duration": entry.get("duration"),
                "url": f"https://www.youtube.com/watch?v={video_id}",
            }
        )
    title = info.get("title") or info.get("playlist_title") or "youtube-course"
    return title, entries


def existing_video(folder: Path) -> Path | None:
    for name in ("video.mp4", "video.mkv", "video.webm", "video.m4a"):
        candidate = folder / name
        if candidate.is_file() and candidate.stat().st_size > 0:
            return candidate
    return None


def download_video(
    video_url: str, folder: Path, quality: int, audio_only: bool, force: bool
) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    found = existing_video(folder)
    if found and not force:
        return found
    if found and force:
        found.unlink()

    ffmpeg = find_ffmpeg()
    if audio_only:
        fmt = "ba[language^=en][ext=m4a]/ba[language^=en]/ba/b"
        merge = None
    else:
        fmt = (
            f"bv*[height<={quality}][vcodec^=avc1][protocol=https]+ba[language^=en][ext=m4a]/"
            f"bv*[height<={quality}][vcodec^=avc1]+ba[language^=en][ext=m4a]/"
            f"bv*[height<={quality}][vcodec^=avc1]+ba/"
            f"bv*[height<={quality}]+ba[language^=en]/b"
        )
        merge = "mp4"
    out = str(folder / "video.%(ext)s")

    options: dict = ydl_base(
        format=fmt,
        outtmpl=out,
        noplaylist=True,
        continuedl=True,
        retries=5,
        fragment_retries=5,
        concurrent_fragment_downloads=4,
        windowsfilenames=True,
    )
    if merge:
        options["merge_output_format"] = merge
    if ffmpeg:
        options["ffmpeg_location"] = str(Path(ffmpeg).parent)

    with yt_dlp.YoutubeDL(options) as downloader:
        downloader.download([video_url])

    found = existing_video(folder)
    if not found:
        raise RuntimeError("download finished without a video file")
    return found


def snippets_from_api(video_id: str) -> tuple[list[dict], str, bool]:
    if YouTubeTranscriptApi is None:
        raise RuntimeError("youtube-transcript-api is not installed")
    fetched = YouTubeTranscriptApi().fetch(video_id, languages=["en", "en-US", "en-GB"])
    snippets = []
    for snippet in fetched:
        text = (snippet.text or "").replace("\n", " ").strip()
        if not text:
            continue
        snippets.append(
            {
                "text": text,
                "start": float(snippet.start),
                "duration": float(snippet.duration),
            }
        )
    return snippets, fetched.language_code, bool(fetched.is_generated)


def parse_vtt(path: Path) -> list[dict]:
    cues: list[str] = []
    stamp: float | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal stamp, buffer
        text = re.sub(r"<[^>]+>", "", " ".join(buffer))
        text = re.sub(r"\s+", " ", text).strip()
        if text and stamp is not None:
            cues.append((stamp, text))
        stamp = None
        buffer = []

    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if "-->" in line:
            flush()
            start = line.split("-->", 1)[0].strip()
            stamp = vtt_timestamp(start)
            continue
        if not line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            continue
        if stamp is None:
            continue
        buffer.append(line)
    flush()
    return dedupe_rolling(cues)


def vtt_timestamp(value: str) -> float:
    value = value.replace(",", ".")
    parts = value.split(":")
    if len(parts) == 3:
        hours, minutes, seconds = parts
    elif len(parts) == 2:
        hours = "0"
        minutes, seconds = parts
    else:
        return 0.0
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def dedupe_rolling(cues: list[tuple[float, str]]) -> list[dict]:
    """YouTube auto-captions repeat a growing line. Keep only the new tail."""
    kept_words: list[str] = []
    snippets: list[dict] = []
    for start, text in cues:
        words = text.split()
        if not words:
            continue
        overlap = 0
        limit = min(len(kept_words), len(words))
        for size in range(limit, 0, -1):
            if kept_words[-size:] == words[:size]:
                overlap = size
                break
        fresh = words[overlap:]
        if not fresh:
            continue
        snippets.append(
            {
                "text": " ".join(fresh),
                "start": start,
                "duration": 0.0,
            }
        )
        kept_words.extend(fresh)
    return snippets


def snippets_from_ytdlp(video_url: str, folder: Path) -> tuple[list[dict], str, bool]:
    options = ydl_base(
        skip_download=True,
        writesubtitles=True,
        writeautomaticsub=True,
        subtitleslangs=["en", "en-US", "en-GB", "en-orig"],
        subtitlesformat="vtt",
        outtmpl=str(folder / "caption"),
        noplaylist=True,
    )
    with yt_dlp.YoutubeDL(options) as downloader:
        downloader.download([video_url])
    files = sorted(folder.glob("caption*.vtt"))
    if not files:
        raise RuntimeError("no English captions on this video")
    preferred = sorted(files, key=lambda path: (".auto." in path.name, len(path.name)))
    snippets = parse_vtt(preferred[0])
    if not snippets:
        raise RuntimeError(f"captions in {preferred[0].name} were empty")
    return snippets, "en", True


def ensure_tool_path() -> None:
    directories = []
    for tool in (find_ffmpeg(), find_node()):
        if tool:
            directories.append(str(Path(tool).parent))
    current = os.environ.get("PATH", "")
    prefix = [item for item in directories if item not in current.split(os.pathsep)]
    if prefix:
        os.environ["PATH"] = os.pathsep.join(prefix + [current])


def transcribe_locally(media: Path, _folder: Path) -> tuple[list[dict], str, bool]:
    """Transcribe a downloaded video when YouTube captions are unavailable."""
    if find_ffmpeg() is None:
        raise RuntimeError("ffmpeg is required to transcribe locally")
    try:
        import mlx_whisper

        result = mlx_whisper.transcribe(
            str(media),
            path_or_hf_repo=WHISPER_REPO,
            verbose=False,
            language="en",
            initial_prompt=WHISPER_PROMPT,
        )
        segments = result.get("segments") or []
    except ImportError:
        try:
            import whisper

            model = whisper.load_model("small")
            result = model.transcribe(str(media), language="en", initial_prompt=WHISPER_PROMPT)
            segments = result.get("segments") or []
        except ImportError as exc:
            raise RuntimeError(
                "no captions, and neither mlx-whisper nor openai-whisper is installed"
            ) from exc

    snippets = []
    for segment in segments:
        text = (segment.get("text") or "").strip()
        logprob = segment.get("avg_logprob")
        no_speech = segment.get("no_speech_prob")
        if not text:
            continue
        if logprob is not None and logprob < -1.0:
            continue
        if no_speech is not None and no_speech > 0.6:
            continue
        if text:
            snippets.append(
                {
                    "text": text,
                    "start": float(segment.get("start") or 0),
                    "duration": float(segment.get("end") or 0)
                    - float(segment.get("start") or 0),
                }
            )
    if not snippets:
        raise RuntimeError("local transcription returned no text")
    return snippets, "en", True


def render_transcript(title: str, url: str, snippets: list[dict], source: str) -> str:
    lines = [title, url, f"source: {source}", ""]
    for snippet in snippets:
        lines.append(f"[{format_timestamp(snippet['start'])}] {snippet['text']}")
    lines.append("")
    return "\n".join(lines)


def is_rate_limited(exc: BaseException) -> bool:
    text = str(exc).lower()
    return any(
        token in text
        for token in (
            "429",
            "too many requests",
            "ip has been blocked",
            "ipblocked",
            "requestblocked",
        )
    )


def wait_for_caption_slot() -> None:
    global _caption_not_before
    now = time.monotonic()
    if _caption_not_before > now:
        time.sleep(_caption_not_before - now)
    _caption_not_before = time.monotonic() + CAPTION_GAP


def with_caption_retries(action, label: str, attempts: int = 3):
    delay = 20.0
    last: Exception | None = None
    for attempt in range(attempts):
        wait_for_caption_slot()
        try:
            return action()
        except Exception as exc:
            last = exc
            if not is_rate_limited(exc) or attempt == attempts - 1:
                raise
            print(f"    {label} rate limited, waiting {delay:.0f}s", flush=True)
            global _caption_not_before
            _caption_not_before = max(_caption_not_before, time.monotonic() + delay)
            time.sleep(delay)
            delay = min(delay * 2, 180.0)
    assert last is not None
    raise last


def save_transcript(
    folder: Path,
    title: str,
    url: str,
    snippets: list[dict],
    language: str,
    generated: bool,
    source: str,
) -> None:
    payload = {
        "title": title,
        "url": url,
        "language": language,
        "auto_generated": generated,
        "source": source,
        "snippets": snippets,
    }
    write_json(folder / "transcript.json", payload)
    text = render_transcript(title, url, snippets, source)
    (folder / "transcript.txt").write_text(text, encoding="utf-8")


def write_bundle(out_dir: Path, course_title: str, records: list[dict]) -> None:
    parts = [course_title, ""]
    for record in records:
        folder = Path(record["folder"])
        transcript = folder / "transcript.txt"
        if transcript.is_file():
            parts.append(transcript.read_text(encoding="utf-8").rstrip())
            parts.append("\n" + ("-" * 72) + "\n")
    (out_dir / "all-transcripts.txt").write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")


def fetch_snippets(video_url: str, video_id: str, folder: Path, engine: str, media: Path | None):
    errors: list[str] = []
    if engine in {"captions", "auto"}:
        try:
            snippets, language, generated = with_caption_retries(
                lambda: snippets_from_api(video_id), "transcript api"
            )
            source = "youtube-auto-captions" if generated else "youtube-captions"
            return snippets, language, generated, source
        except Exception as exc:  # network, disabled captions, parser changes
            errors.append(f"transcript api: {exc}")
            if is_rate_limited(exc):
                raise RuntimeError("; ".join(errors)) from exc
        try:
            snippets, language, generated = with_caption_retries(
                lambda: snippets_from_ytdlp(video_url, folder), "yt-dlp captions"
            )
            return snippets, language, generated, "youtube-vtt"
        except Exception as exc:
            errors.append(f"yt-dlp captions: {exc}")
    if engine in {"whisper", "auto"}:
        if media is None:
            raise RuntimeError("local transcription needs the video downloaded first")
        snippets, language, generated = transcribe_locally(media, folder)
        return snippets, language, generated, "whisper"
    raise RuntimeError("; ".join(errors) or "no transcript")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL, help="playlist or video URL")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output directory")
    parser.add_argument("--quality", type=int, default=1080, help="max video height")
    parser.add_argument("--start", type=int, default=1, help="first playlist index to process")
    parser.add_argument("--limit", type=int, default=0, help="stop after this many videos; 0 means all")
    parser.add_argument("--list", action="store_true", help="print the playlist and exit")
    parser.add_argument("--transcripts-only", action="store_true")
    parser.add_argument("--videos-only", action="store_true")
    parser.add_argument("--audio-only", action="store_true", help="download audio instead of video")
    parser.add_argument(
        "--engine",
        choices=("captions", "whisper", "auto"),
        default="captions",
        help="captions uses YouTube subtitles; whisper transcribes locally; auto tries captions then whisper",
    )
    parser.add_argument("--force", action="store_true", help="redo files that already exist")
    parser.add_argument("--sleep", type=float, default=0.5, help="pause between videos, in seconds")
    parser.add_argument(
        "--caption-gap",
        type=float,
        default=4.0,
        help="minimum seconds between caption requests",
    )
    return parser.parse_args()


def load_records(path: Path) -> dict[str, dict]:
    if not path.is_file():
        return {}
    payload = json.loads(path.read_text())
    return {item["id"]: item for item in payload.get("videos") or [] if item.get("id")}


def main() -> int:
    global CAPTION_GAP
    args = parse_args()
    CAPTION_GAP = args.caption_gap
    ensure_tool_path()
    if args.engine in {"captions", "auto"} and YouTubeTranscriptApi is None:
        print(
            "youtube-transcript-api is not installed; falling back to yt-dlp captions.",
            flush=True,
        )

    print("Reading playlist...", flush=True)
    course_title, entries = list_playlist(args.url)
    if not entries:
        sys.exit(f"No videos found at {args.url}")
    selected = [entry for entry in entries if entry["index"] >= args.start]
    if args.limit:
        selected = selected[: args.limit]

    print(f"{course_title}: {len(entries)} videos, processing {len(selected)}", flush=True)
    if args.list:
        for entry in selected:
            duration = entry["duration"]
            clock = format_timestamp(duration) if isinstance(duration, (int, float)) else "?"
            print(f"{entry['index']:03d}  {clock:>8}  {entry['title']}")
        return 0
    if not selected:
        sys.exit("Nothing to do. Check --start and --limit.")

    out_dir = args.out.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = out_dir / "manifest.json"
    saved = load_records(manifest_path)
    failures = 0
    processed = 0
    caption_blocks = 0
    stopped_for_rate_limit = False
    last_index = max(entry["index"] for entry in entries)

    for entry in selected:
        folder = out_dir / safe_dirname(entry["index"], entry["title"])
        folder.mkdir(parents=True, exist_ok=True)
        record = {
            "index": entry["index"],
            "id": entry["id"],
            "title": entry["title"],
            "url": entry["url"],
            "duration": entry["duration"],
            "folder": str(folder),
            "video": None,
            "transcript": None,
            "error": None,
        }
        print(f"[{entry['index']:03d}/{last_index:03d}] {entry['title']}", flush=True)

        media: Path | None = existing_video(folder)
        if not args.transcripts_only:
            try:
                media = download_video(
                    entry["url"], folder, args.quality, args.audio_only, args.force
                )
                record["video"] = str(media)
                print(
                    f"    video {media.name} ({media.stat().st_size / 1_048_576:.1f} MB)",
                    flush=True,
                )
            except Exception as exc:
                record["error"] = f"video: {exc}"
                print(f"    video failed: {exc}", flush=True)
        elif media:
            record["video"] = str(media)

        if not args.videos_only:
            transcript_path = folder / "transcript.txt"
            try:
                if transcript_path.is_file() and not args.force:
                    record["transcript"] = str(transcript_path)
                    print("    transcript already saved", flush=True)
                else:
                    snippets, language, generated, source = fetch_snippets(
                        entry["url"], entry["id"], folder, args.engine, media
                    )
                    save_transcript(
                        folder,
                        entry["title"],
                        entry["url"],
                        snippets,
                        language,
                        generated,
                        source,
                    )
                    record["transcript"] = str(folder / "transcript.txt")
                    print(
                        f"    transcript {len(snippets)} lines via {source} ({language})",
                        flush=True,
                    )
            except Exception as exc:
                message = f"transcript: {exc}"
                record["error"] = f"{record['error']}; {message}" if record["error"] else message
                print(f"    transcript failed: {exc}", flush=True)
                if is_rate_limited(exc):
                    caption_blocks += 1
                else:
                    caption_blocks = 0
            else:
                caption_blocks = 0

        if record["error"]:
            failures += 1
        processed += 1
        saved[record["id"]] = record
        ordered = sorted(saved.values(), key=lambda item: item["index"])
        write_json(
            manifest_path,
            {
                "title": course_title,
                "url": args.url,
                "videos": ordered,
            },
        )
        if caption_blocks >= 3:
            stopped_for_rate_limit = True
            print(
                "YouTube is still blocking caption requests. "
                "Stopping so the block can cool off. Re-run with --transcripts-only.",
                flush=True,
            )
            break
        if args.sleep and entry is not selected[-1]:
            time.sleep(args.sleep)

    if not args.videos_only:
        write_bundle(out_dir, course_title, ordered)

    done = processed - failures
    print(f"Finished {done}/{len(selected)} in {out_dir}", flush=True)
    if stopped_for_rate_limit or failures:
        print(f"{failures} videos had errors. Re-run the same command to resume.", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nStopped. Re-run the same command to resume.", file=sys.stderr)
        raise SystemExit(130)
