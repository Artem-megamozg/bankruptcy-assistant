from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    GIGACHAT_CREDENTIALS: str = os.getenv("GIGACHAT_CREDENTIALS", "MDE5ZGNkZTctMDhlMS03MjE4LWFiZmUtMjRmNTBjYmVlYjQxOmJjOWQ2MGJlLTA4ZmEtNDZiMi1hOTkwLTRlNDI4NDE2NzUzNw==")
    GIGACHAT_SCOPE: str = os.getenv("GIGACHAT_SCOPE", "GIGACHAT_API_PERS")
    GIGACHAT_MODEL: str = os.getenv("GIGACHAT_MODEL", "GigaChat")
    GIGACHAT_VERIFY_SSL_CERTS: bool = (
        os.getenv("GIGACHAT_VERIFY_SSL_CERTS", "false").lower() == "true"
    )
    GIGACHAT_BASE_URL: str = os.getenv(
        "GIGACHAT_BASE_URL",
        "https://gigachat.devices.sberbank.ru/api/v1"
    )
    GIGACHAT_AUTH_URL: str = os.getenv(
        "GIGACHAT_AUTH_URL",
        "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
    )
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))


settings = Settings()