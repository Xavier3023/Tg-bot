import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram import Bot
from aiogram.client.session.aiohttp import AiohttpSession

# SOCKS5 прокси
bot = Bot(
    token="8627952530:AAFSDlUKDd04q_xpyJkmUnWZ4ghP_B1G_oU",
    session=AiohttpSession(
        connector = aiohttp.SOCKSProxyConnector.from_url("socks5://NogtiUIbot:eec8f164f338f20e2e3c7a0f4e0408a51270726f787974672e666974@185.154.193.219:443")
    )
)


# Токен вашего бота
API_TOKEN = "8627952530:AAFSDlUKDd04q_xpyJkmUnWZ4ghP_B1G_oU"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Функция создания inline-клавиатуры
def get_inline_keyboard():
    builder = InlineKeyboardBuilder()
    
    # Кнопка с callback_data (обработка на стороне бота)
    builder.button(text="📝 Регистрация", callback_data="register")
    builder.button(text="ℹ️ Информация", callback_data="info")
    
    # Кнопка с URL (открывает ссылку)
    builder.button(text="🌐 Сайт", url="https://example.com")
    
    # Кнопка для перехода в канал/группу
    builder.button(text="📢 Наш канал", url="https://t.me/example")
    
    # Разделение кнопок на строки
    builder.adjust(2)  # 2 кнопки в ряд
    
    return builder.as_markup()

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Выбери действие:",
        reply_markup=get_inline_keyboard()
    )

# Обработчик callback-запросов (нажатие на inline-кнопку)
@dp.callback_query()
async def handle_callback(callback: types.CallbackQuery):
    # Разные действия в зависимости от callback_data
    if callback.data == "register":
        await callback.message.answer("📝 Вы выбрали регистрацию!\nЗаполните анкету...")
        await callback.answer()  # Убирает "часики" на кнопке
    
    elif callback.data == "info":
        info_text = """
ℹ️ <b>Информация о боте:</b>

• Версия: 1.0.0
• Создан: aiogram 3.x
• Функции: inline-кнопки
        """
        await callback.message.answer(info_text, parse_mode="HTML")
        await callback.answer()

# Запуск бота
async def main():
    print("Запускаю...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
