# CampusAI Chat API Module
from .router import router
from .service import ChatService
from .schemas import ChatAskRequest, ChatAskResponse

__all__ = ["router", "ChatService", "ChatAskRequest", "ChatAskResponse"]
