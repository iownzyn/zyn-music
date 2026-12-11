# ZYN MUSIC keep-alive worker
import asyncio
from urllib.parse import urlsplit

import aiohttp

from SayaMusic.logging import LOGGER

_LOGGER = LOGGER(__name__)


async def keep_alive_loop(public_url: str, interval: int = 120, timeout: int = 15):
    """Ping this Render service's lightweight health route until cancelled."""
    base_url = (public_url or "").strip().rstrip("/")
    parsed = urlsplit(base_url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        _LOGGER.warning("Keep-alive disabled: PUBLIC_SERVICE_URL is not a valid HTTP(S) URL.")
        return

    ping_url = f"{base_url}/api/ping"
    request_timeout = aiohttp.ClientTimeout(total=max(3, int(timeout)))
    sleep_seconds = max(30, int(interval))

    async with aiohttp.ClientSession(timeout=request_timeout) as session:
        while True:
            try:
                async with session.get(ping_url) as response:
                    if response.status == 200:
                        _LOGGER.info("Keep-alive ping succeeded.")
                    else:
                        _LOGGER.warning(
                            "Keep-alive ping returned HTTP %s.", response.status
                        )
            except asyncio.CancelledError:
                raise
            except (aiohttp.ClientError, asyncio.TimeoutError) as exc:
                _LOGGER.warning("Keep-alive request failed: %s", type(exc).__name__)
            except Exception as exc:
                _LOGGER.exception("Unexpected keep-alive error: %s", type(exc).__name__)

            await asyncio.sleep(sleep_seconds)
