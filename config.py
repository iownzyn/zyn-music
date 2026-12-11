# ZYN MUSIC configuration; original Saya Music attribution retained in LICENSE.
import re
from os import getenv
from dotenv import load_dotenv
from pyrogram import filters

# Load environment variables from .env file
load_dotenv()


def _required(name: str) -> str:
    value = getenv(name)
    if not value:
        raise SystemExit(f"[ERROR] - Missing required environment variable: {name}")
    return value


def _required_int(name: str) -> int:
    value = _required(name)
    try:
        return int(value)
    except ValueError as exc:
        raise SystemExit(f"[ERROR] - {name} must be a valid integer.") from exc


def _optional_int(name: str, default: int, minimum: int) -> int:
    try:
        return max(minimum, int(getenv(name, str(default))))
    except (TypeError, ValueError):
        return default


# ── Core bot config ────────────────────────────────────────────────────────────
API_ID = _required_int("API_ID")
API_HASH = _required("API_HASH")
BOT_TOKEN = _required("BOT_TOKEN")

OWNER_ID = int(getenv("OWNER_ID", "9100108789"))
OWNER_USERNAME = getenv("OWNER_USERNAME", "shadowxtemp").lstrip("@")
OWNER_NAME = getenv("OWNER_NAME", "𝒁𝒂𝒚𝒏 𝑴𝒂𝒍𝒊𝒌")
BOT_USERNAME = getenv("BOT_USERNAME", "ZynMusicBot").lstrip("@")
BOT_NAME = getenv("BOT_NAME", "𝐙𝐘𝐍 𝐌𝐔𝐒𝐈𝐂 🎧")
ASSUSERNAME = getenv("ASSUSERNAME", "")

# ── Database & logging ─────────────────────────────────────────────────────────
MONGO_DB_URI = _required("MONGO_DB_URI")
LOGGER_ID = int(getenv("LOGGER_ID", "-1004420640566"))

# ── Limits (durations in min/sec; sizes in bytes) ──────────────────────────────
DURATION_LIMIT_MIN = int(getenv("DURATION_LIMIT", 300))
SONG_DOWNLOAD_DURATION = int(getenv("SONG_DOWNLOAD_DURATION", "1200"))
SONG_DOWNLOAD_DURATION_LIMIT = int(getenv("SONG_DOWNLOAD_DURATION_LIMIT", "1800"))
TG_AUDIO_FILESIZE_LIMIT = int(getenv("TG_AUDIO_FILESIZE_LIMIT", "157286400"))
TG_VIDEO_FILESIZE_LIMIT = int(getenv("TG_VIDEO_FILESIZE_LIMIT", "1288490189"))
PLAYLIST_FETCH_LIMIT = int(getenv("PLAYLIST_FETCH_LIMIT", "30"))

# ── External APIs ──────────────────────────────────────────────────────────────
COOKIE_URL = getenv("COOKIE_URL", "")  # Optional Netscape-format YouTube cookies URL; never use a public shared session.
API_URL = getenv("API_URL", "https://pvtz.nexgenbots.xyz")
VIDEO_API_URL = getenv("VIDEO_API_URL", "https://api.video.nexgenbots.xyz")
API_KEY = getenv("API_KEY", "")
YOUTUBE_API_KEY = getenv("YOUTUBE_API_KEY", "")
JAMENDO_CLIENT_ID = getenv("JAMENDO_CLIENT_ID", "")
DEEP_API = getenv("DEEP_API", "")

# ── Render keep-alive ──────────────────────────────────────────────────────────
PUBLIC_SERVICE_URL = getenv("PUBLIC_SERVICE_URL") or getenv("RENDER_EXTERNAL_URL", "")
KEEP_ALIVE_ENABLED = getenv("KEEP_ALIVE_ENABLED", "true").strip().lower() not in {
    "0", "false", "no", "off"
}
KEEP_ALIVE_INTERVAL = _optional_int("KEEP_ALIVE_INTERVAL", 120, 30)
KEEP_ALIVE_TIMEOUT = _optional_int("KEEP_ALIVE_TIMEOUT", 15, 3)

# ── Git / updates ──────────────────────────────────────────────────────────────
UPSTREAM_REPO = getenv("UPSTREAM_REPO", "https://github.com/iownzyn/zyn-music")
UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH", "main")
GIT_TOKEN = getenv("GIT_TOKEN")  # needed if repo is private

# ── Support links ──────────────────────────────────────────────────────────────
SUPPORT_CHANNEL = getenv("SUPPORT_CHANNEL", "https://t.me/zynmusicupdates")
SUPPORT_CHAT = getenv("SUPPORT_CHAT", "https://t.me/zynchatgc")

# ── Assistant auto-leave ───────────────────────────────────────────────────────
AUTO_LEAVING_ASSISTANT = False
AUTO_LEAVE_ASSISTANT_TIME = int(getenv("ASSISTANT_LEAVE_TIME", "3600"))

# ── Debug ──────────────────────────────────────────────────────────────────────
DEBUG_IGNORE_LOG = True

# ── Spotify (optional) ─────────────────────────────────────────────────────────
SPOTIFY_CLIENT_ID = getenv("SPOTIFY_CLIENT_ID", "")
SPOTIFY_CLIENT_SECRET = getenv("SPOTIFY_CLIENT_SECRET", "")

# ── Session strings (optional) ─────────────────────────────────────────────────
STRING1 = getenv("STRING_SESSION")
STRING2 = getenv("STRING_SESSION2")
STRING3 = getenv("STRING_SESSION3")
STRING4 = getenv("STRING_SESSION4")
STRING5 = getenv("STRING_SESSION5")

# ── Media assets ───────────────────────────────────────────────────────────────
# Set START_VIDEO_URL (or comma-separated START_VIDS) in Render once the
# final Zayn × Alfiya welcome video asset is uploaded to a stable HTTPS host.
_default_start_video = "https://litter.catbox.moe/ge4ds72i538f45q2.mp4"
START_VIDS = [
    url.strip()
    for url in getenv("START_VIDS", getenv("START_VIDEO_URL", _default_start_video)).split(",")
    if url.strip()
]
STICKERS = [
    "CAACAgUAAxkBAAEDt9Np-fu9lBKL7octL4Pd5XkcyCj-qQACzhsAAuwSIFQNutRA9ZkJSjsE",
    "CAACAgUAAxkBAAEDt9dp-fv1sv9-j3okIltpNFS9tzZgRAACJhcAAtU0IFSHj_3D1IPNozsE",
]
HELP_IMG_URL = "https://litter.catbox.moe/ejtf4k5gi1nav49v.jpg"
PING_VID_URL = "https://litter.catbox.moe/ge4ds72i538f45q2.mp4"
PLAYLIST_IMG_URL = "https://litter.catbox.moe/ejtf4k5gi1nav49v.jpg"
STATS_VID_URL = "https://litter.catbox.moe/ge4ds72i538f45q2.mp4"
TELEGRAM_AUDIO_URL = "https://litter.catbox.moe/ejtf4k5gi1nav49v.jpg"
TELEGRAM_VIDEO_URL = "https://litter.catbox.moe/ejtf4k5gi1nav49v.jpg"
STREAM_IMG_URL = "https://litter.catbox.moe/ejtf4k5gi1nav49v.jpg"
SOUNCLOUD_IMG_URL = "https://litter.catbox.moe/ejtf4k5gi1nav49v.jpg"
YOUTUBE_IMG_URL = "https://litter.catbox.moe/ejtf4k5gi1nav49v.jpg"
SPOTIFY_ARTIST_IMG_URL = SPOTIFY_ALBUM_IMG_URL = SPOTIFY_PLAYLIST_IMG_URL = YOUTUBE_IMG_URL

# ── Helpers ────────────────────────────────────────────────────────────────────
def time_to_seconds(time: str) -> int:
    return sum(int(x) * 60**i for i, x in enumerate(reversed(time.split(":"))))

DURATION_LIMIT = time_to_seconds(f"{DURATION_LIMIT_MIN}:00")

# ───── Bot Introduction Messages ───── #
AYU = ["", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]
AYUV = [
    "\"ʜᴇʟʟᴏ - {0},\n\n ɪᴛ'ꜱ ᴍᴇ !\n\n┏━━━━━━━━━━━━━━━━━⧫\n┠ ◆ ꜱᴜᴘᴘᴏʀᴛɪɴɢ ᴘʟᴀᴛꜰᴏʀᴍꜱ : ʏᴏᴜᴛᴜʙᴇ, ꜱᴘᴏᴛɪꜰʏ,\n┠ ◆ ʀᴇꜱꜱᴏ, ᴀᴘᴘʟᴇᴍᴜꜱɪᴄ , ꜱᴏᴜɴᴅᴄʟᴏᴜᴅ ᴇᴛᴄ.\n┗━━━━━━━━━━━━━━━━━⧫\n┏━━━━━━━━━━━━━━━━━⧫\n┠  Uᴘᴛɪᴍᴇ : {2}\n┠  SᴇʀᴠᴇʀSᴛᴏʀᴀɢᴇ : {3}\n┠  CPU Lᴏᴀᴅ : {4}\n┠  RAM Cᴏɴsᴜᴘᴛɪᴏɴ : {5}\n┠  ᴜꜱᴇʀꜱ : {6}\n┠  ᴄʜᴀᴛꜱ : {7}\n┗━━━━━━━━━━━━━━━━━⧫\n\n 𝒁𝒂𝒚𝒏 𝑴𝒂𝒍𝒊𝒌\"",
    "\"ʜᴇʟʟᴏ - {0},\n\n ɪᴛ'ꜱ ᴍᴇ !\n\n┏━━━━━━━━━━━━━━━━━⧫\n┠ ◆ ꜱᴜᴘᴘᴏʀᴛɪɴɢ ᴘʟᴀᴛꜰᴏʀᴍꜱ : ʏᴏᴜᴛᴜʙᴇ, ꜱᴘᴏᴛɪꜰʏ,\n┠ ◆ ʀᴇꜱꜱᴏ, ᴀᴘᴘʟᴇᴍᴜꜱɪᴄ , ꜱᴏᴜɴᴅᴄʟᴏᴜᴅ ᴇᴛᴄ.\n┗━━━━━━━━━━━━━━━━━⧫\n┏━━━━━━━━━━━━━━━━━⧫\n┠  Uᴘᴛɪᴍᴇ : {2}\n┠  SᴇʀᴠᴇʀSᴛᴏʀᴀɢᴇ : {3}\n┠  CPU Lᴏᴀᴅ : {4}\n┠  RAM Cᴏɴsᴜᴘᴛɪᴏɴ : {5}\n┠  ᴜꜱᴇʀꜱ : {6}\n┠  ᴄʜᴀᴛꜱ : {7}\n┗━━━━━━━━━━━━━━━━━⧫\n\n 𝒁𝒂𝒚𝒏 𝑴𝒂𝒍𝒊𝒌\"",
]

# ── Runtime structures ─────────────────────────────────────────────────────────
BANNED_USERS = filters.user()
adminlist, lyrical, autoclean, confirmer = {}, {}, [], {}

# ── Minimal validation ─────────────────────────────────────────────────────────
if SUPPORT_CHANNEL and not re.match(r"^https?://", SUPPORT_CHANNEL):
    raise SystemExit("[ERROR] - Invalid SUPPORT_CHANNEL URL. Must start with https://")

if SUPPORT_CHAT and not re.match(r"^https?://", SUPPORT_CHAT):
    raise SystemExit("[ERROR] - Invalid SUPPORT_CHAT URL. Must start with https://")
