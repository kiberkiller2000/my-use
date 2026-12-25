import asyncio
from telethon import TelegramClient, events, Button

# Данные твоего аккаунта Telegram (взять на https://my.telegram.org)
API_ID = 37482868
API_HASH = "326dc7572817f4caef010d8682e20387"

# Токен бота из @BotFather и ссылка на твой сайт с index.html и song.mp3
BOT_TOKEN = "9118886587:AAH8zKpiktQched_mueXc_Qrl_Fz6YlGgpM"
WEBAPP_URL = "https://kiberkiller2000.github.io/my-use/"

# Запускаем юзербот (от твоего аккаунта) и вспомогательного бота (для inline-кнопки WebApp)
user = TelegramClient("my_account", API_ID, API_HASH)
bot = TelegramClient("helper_bot", API_ID, API_HASH)


@bot.on(events.InlineQuery)
async def inline_handler(event):
    if event.text.strip() == "for_girl":
        result = event.builder.article(
            title="Для тебя 🌸",
            text="<i>для тебя 🌸</i>",
            parse_mode="html",
            buttons=[
                [Button.web_view("открыть", WEBAPP_URL)]
            ]
        )
        await event.answer([result], cache_time=0)


@user.on(events.NewMessage(outgoing=True, pattern=r"^\.длятя$"))
async def trigger_handler(event):
    chat_id = event.chat_id
    bot_me = await bot.get_me()

    # Делаем inline-запрос от твоего аккаунта к своему боту и отправляем результат с кнопкой
    results = await user.inline_query(bot_me.username, "for_girl")
    if results:
        await results[0].click(chat_id)
        await event.delete()


async def main():
    await bot.start(bot_token=BOT_TOKEN)
    await user.start()
    print("Готово! Напиши в любом чате .длятя")
    await asyncio.gather(
        bot.run_until_disconnected(),
        user.run_until_disconnected()
    )


if __name__ == "__main__":
    asyncio.run(main())
