import re


class PrivacyGuard:
    EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
    NIK_PATTERN = re.compile(r"\b\d{16}\b")
    PHONE_PATTERN = re.compile(r"(?:\+62|62|0)8[1-9][0-9]{6,10}\b")

    @classmethod
    def mask_pii(cls, teks: str) -> str:
        teks = cls.EMAIL_PATTERN.sub("[EMAIL_REDACTED]", teks)
        teks = cls.NIK_PATTERN.sub("[NIK_REDACTED]", teks)
        teks = cls.PHONE_PATTERN.sub("[PHONE_REDACTED]", teks)
        return teks
