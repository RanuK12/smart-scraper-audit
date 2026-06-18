import logging
import time
from typing import Optional, Dict, Any
import httpx
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

class Scraper:
    """A production-ready web scraper using httpx and BeautifulSoup."""

    def __init__(
        self,
        timeout: float = 10.0,
        max_retries: int = 3,
        backoff_factor: float = 1.5,
        user_agent: Optional[str] = None,
    ) -> None:
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.user_agent = user_agent or (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/91.0.4472.124 Safari/537.36"
        )

    def _get_headers(self) -> Dict[str, str]:
        return {"User-Agent": self.user_agent}

    def scrape(self, url: str) -> Dict[str, Any]:
        """Scrape a URL and return a dictionary with extracted data."""
        last_exception: Optional[Exception] = None
        for attempt in range(1, self.max_retries + 1):
            try:
                with httpx.Client(timeout=self.timeout) as client:
                    response = client.get(url, headers=self._get_headers())
                    response.raise_for_status()
                    soup = BeautifulSoup(response.text, "html.parser")
                    title = soup.title.string.strip() if soup.title else ""
                    # Extract all text content (simplified)
                    content = soup.get_text(separator="\n", strip=True)
                    return {
                        "url": url,
                        "status_code": response.status_code,
                        "title": title,
                        "content": content,
                        "html": response.text,
                    }
            except (httpx.HTTPError, httpx.TimeoutException) as exc:
                last_exception = exc
                logger.warning(
                    "Attempt %d/%d failed for %s: %s",
                    attempt,
                    self.max_retries,
                    url,
                    exc,
                )
                if attempt < self.max_retries:
                    sleep_time = self.backoff_factor ** (attempt - 1)
                    time.sleep(sleep_time)
        # All retries exhausted
        return {
            "url": url,
            "status_code": 0,
            "title": "",
            "content": "",
            "html": "",
            "error": str(last_exception) if last_exception else "Unknown error",
        }
