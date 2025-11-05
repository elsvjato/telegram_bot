__all__ = ("router",)

from aiogram import Router

from .common import router as common_router
from .media_handlers import router as media_router
from .questions import router as questions_router

router = Router(name=__name__)

router.include_routers(
    questions_router,
    media_router,
)

# this one has to be the last!
router.include_router(common_router)