import time
import requests

class RecaptchaV3Solver:

    def __init__(self, api_key:str):
        self.api_key = api_key

    def resolver(self, site_key:str, site_url:str, action:str="submit"):
        response = requests.post(
            "http://2captcha.com/in.php",
            data={
                "key":self.api_key,
                "method":"userecaptcha",
                "version":"v3",
                "action":action,
                "googlekey":site_key,
                "pageurl":site_url,
                "json": ''
            }
        ).json()

        if response["status"] != 1:
            raise Exception(f"Erro 2Captcha: {response}")
        
        captcha_id = response["request"]

        for _ in range(30):
            time.sleep(5)
            result = requests.get(
                "http://2captcha.com/res.php",
                params={
                    "key":self.api_key,
                    "action":"get",
                    "id":captcha_id,
                    "json":1
                }                  
            ).json()

            if result["status"] == 1:
                return result["request"]
            
        raise TimeoutError("Timeout ao resolver reCAPTCHA v3")