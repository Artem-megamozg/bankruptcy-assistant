from gigachat import GigaChat
from gigachat.models import Chat, Messages
from gigachat.exceptions import GigaChatException
import logging

from app.config import settings
from app.services.context_service import SYSTEM_PROMPT

logger = logging.getLogger(__name__)


class GigaChatService:
    """Сервис для работы с GigaChat API"""

    def __init__(self):
        self.client = self._init_client()

    def _init_client(self) -> GigaChat:
        """Инициализация клиента GigaChat с авторизацией"""
        try:
            client = GigaChat(
                credentials=settings.GIGACHAT_CREDENTIALS,
                scope=settings.GIGACHAT_SCOPE,
                model=settings.GIGACHAT_MODEL,
                verify_ssl_certs=settings.GIGACHAT_VERIFY_SSL_CERTS,
                base_url=settings.GIGACHAT_BASE_URL,
                auth_url=settings.GIGACHAT_AUTH_URL,
            )
            logger.info("GigaChat client initialized successfully")
            return client
        except Exception as e:
            logger.error(f"Failed to initialize GigaChat client: {e}")
            raise

    async def get_response(self, user_message: str) -> str:
        """Получить ответ от GigaChat с учётом системного промпта"""
        try:
            # Формируем полный текст для отправки
            full_text = f"""{SYSTEM_PROMPT}

Вопрос сотрудника КЦ: {user_message}

Дай развёрнутый ответ, который поможет менеджеру проконсультировать клиента."""

            # Старый API — передаём просто строку
            response = self.client.chat(full_text)

            # response — это объект ChatCompletionResponse (старый формат)
            # У него есть response.choices[0].message.content
            if hasattr(response, 'choices') and response.choices:
                return response.choices[0].message.content

            # На всякий случай пробуем messages
            if hasattr(response, 'messages') and response.messages:
                content = response.messages[0].content
                if isinstance(content, str):
                    return content
                elif isinstance(content, list) and len(content) > 0:
                    return content[0].text if hasattr(content[0], 'text') else str(content[0])

            return str(response)

        except GigaChatException as e:
            logger.error(f"GigaChat API error: {e}")
            return f"Ошибка при обращении к GigaChat API: {str(e)}"
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            import traceback
            traceback.print_exc()
            return f"Произошла непредвиденная ошибка: {str(e)}"


# Ленивая инициализация
gigachat_service = None


def get_gigachat_service() -> GigaChatService:
    """Ленивая инициализация сервиса"""
    global gigachat_service
    if gigachat_service is None:
        gigachat_service = GigaChatService()
    return gigachat_service