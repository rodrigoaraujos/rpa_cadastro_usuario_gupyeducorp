import httpx
import asyncio
import time

TWO_CAPTCHA_API_KEY = "1a391367d09e000206e0ebf41ce1594b"


def resolver_captcha(
    website_key: str, website_url: str, action="login", min_score=0.3
):
    """
    Resolve reCAPTCHA v3 usando 2Captcha
    """
    with httpx.Client() as session:
        # 1. Enviar captcha para resolução
        payload = {
            "key": TWO_CAPTCHA_API_KEY,
            "method": "userrecaptcha",
            "googlekey": website_key,
            "pageurl": website_url,
            "version": "v3",
            "action": action,
            "min_score": min_score,
            "json": 1,
        }

        resp = session.post("http://2captcha.com/in.php", data=payload)
        result = resp.json()

        if result["status"] != 1:
            raise Exception(f"Erro ao enviar captcha: {result}")

        captcha_id = result["request"]

        # 2. Polling até resolver
        for _ in range(30):  # até ~60s
            time.sleep(2)

            params = {
                "key": TWO_CAPTCHA_API_KEY,
                "action": "get",
                "id": captcha_id,
                "json": 1,
            }

            resp = session.get(
                "http://2captcha.com/res.php", params=params
            )
            result = resp.json()

            if result["status"] == 1:
                return result["request"]

            if result["request"] != "CAPCHA_NOT_READY":
                raise Exception(f"Erro ao resolver captcha: {result}")

        raise TimeoutError("Timeout ao resolver reCAPTCHA v3")
