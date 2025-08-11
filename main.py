from pyrogram import Client, filters
import asyncio

API_ID = 12345
API_HASH = "qwerty"
app = Client("my_account", api_id=API_ID, api_hash=API_HASH)

@app.on_message(filters.command("stat") & filters.group)
async def stat_command(client, message):
    await app.start()
    chat_id = message.chat.id
    progress = await message.reply("📊 Собираю статистику сообщений... Это может занять некоторое время...")
    
    try:
        user_msg_count = {}
        total_msg = 0
        
        #сбор статы
        async for msg in client.get_chat_history(chat_id):
            total_msg += 1
            user_id = msg.from_user.id if msg.from_user else "unknown"
            user_msg_count[user_id] = user_msg_count.get(user_id, 0) + 1 
            if total_msg % 500 == 0:
                await progress.edit_text(f"📊 Обработано {total_msg} сообщений...")
        
        response = f"📈 Статистика чата:\n\nВсего сообщений: {total_msg}\n\nТоп активных пользователей:\n"
        
        #сортировка по убыванию
        sorted_users = sorted(user_msg_count.items(), key=lambda x: x[1], reverse=True)
        
        #формируется топчик
        for i, (user_id, count) in enumerate(sorted_users[:25], 1):
            if user_id != "unknown":
                try:
                    user = await client.get_users(user_id)
                    username = f"@{user.username}" if user.username else f"{user.first_name or 'Без имени'}"
                    response += f"{i}. {username}: {count}\n"
                except:
                    response += f"{i}. Пользователь {user_id}: {count}\n"
            else:
                response += f"{i}. Неизвестный пользователь: {count}\n"
        
        await progress.edit_text(response)
        
    except Exception as e:
        await progress.edit_text(f"Ошибка: {str(e)}")

print("Юзербот запущен. Отправь /stat в любом групповом чате.")

if __name__ == "__main__":
    app.run()