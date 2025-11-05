from aiogram import Router

from .handlers import router as handlers_router

router = Router(name="questions")

router.include_router(
    handlers_router,
)