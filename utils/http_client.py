"""HTTP client wrapper with retry logic and proxy support."""
import requests
import random
import time
from typing import Optional, Dict, Any
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from utils.logger import logger


class HttpClient:
    """HTTP client with advanced features."""

    def __init__(self):
        self.timeout = int(os.getenv("BROWSER_TIMEOUT", 30))
        self.retry_attempts = int(os.getenv("RETRY_ATTEMPTS", 3))
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
            "Mozilla/5.0 (iPhone; CPU iPhone OS 14_7_1 like Mac OS X) AppleWebKit/605.1.15"
        ]
        self.use_proxy = os.getenv("USE_PROXY", "false").lower() == "true"
        self.proxy_list = os.getenv("PROXY_LIST", "").split(",") if self.use_proxy else []

    def _get_session(self) -> requests.Session:
        """Create session with retry strategy."""
        session = requests.Session()
        
        retry_strategy = Retry(
            total=self.retry_attempts,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS"],
            backoff_factor=1
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session

    def _get_headers(self) -> Dict[str, str]:
        """Get randomized headers."""
        return {
            "User-Agent": random.choice(self.user_agents),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1"
        }

    def _get_proxy(self) -> Optional[Dict[str, str]]:
        """Get random proxy from list."""
        if not self.use_proxy or not self.proxy_list:
            return None
        proxy = random.choice(self.proxy_list)
        return {"http": proxy, "https": proxy}

    def get(self, url: str, **kwargs) -> Optional[requests.Response]:
        """Send GET request with retry logic."""
        session = self._get_session()
        headers = self._get_headers()
        proxy = self._get_proxy()
        
        try:
            response = session.get(
                url,
                headers=headers,
                proxies=proxy,
                timeout=self.timeout,
                **kwargs
            )
            response.raise_for_status()
            logger.info(f"GET {url} - Status: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"GET {url} failed: {str(e)}")
            return None
        finally:
            session.close()

    def post(self, url: str, data: Optional[Dict] = None, json: Optional[Dict] = None, **kwargs) -> Optional[requests.Response]:
        """Send POST request with retry logic."""
        session = self._get_session()
        headers = self._get_headers()
        proxy = self._get_proxy()
        
        try:
            response = session.post(
                url,
                headers=headers,
                proxies=proxy,
                timeout=self.timeout,
                data=data,
                json=json,
                **kwargs
            )
            response.raise_for_status()
            logger.info(f"POST {url} - Status: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"POST {url} failed: {str(e)}")
            return None
        finally:
            session.close()


http_client = HttpClient()
import os
