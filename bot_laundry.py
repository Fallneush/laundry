import telebot

API_TOKEN = '8605879800:AAGnTz_vVdRTy6584AQDl8TtOSdvGvxKrg8'
ADMIN_ID = 5232904748 # Chat ID Anda
bot = telebot.TeleBot(API_TOKEN)

# 1. Handler untuk Start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Halo! Jika website sedang loading, Anda bisa pesan manual di sini. 😊")

# 2. Handler untuk Balasan Admin (HARUS DI ATAS handle_all)
@bot.message_handler(func=lambda message: message.reply_to_message is not None)
def reply_to_user(message):
    if message.chat.id == ADMIN_ID:
        try:
            # Mengambil user_id dari teks pesan yang di-reply oleh admin
            original_msg_text = message.reply_to_message.text
            user_id = original_msg_text.split("ID: ")[1].split("\n")[0].strip()
            
            bot.send_message(user_id, f"💬 *Pesan dari Admin:* \n{message.text}", parse_mode="Markdown")
            bot.reply_to(message, "✅ Pesan berhasil terbalas ke pembeli.")
        except Exception as e:
            bot.reply_to(message, f"❌ Gagal membalas. Format ID tidak ditemukan.\nError: {e}")

# 3. Handler untuk Pesanan/Chat Umum
@bot.message_handler(func=lambda message: True)
def handle_all(message):
    text = message.text.upper()
    user_info = f"👤 Dari: @{message.from_user.username} (ID: {message.chat.id})"
    
    # Deteksi Pesanan dari Website
    if "PESANAN BARU WEBSITE" in text:
        # Kirim notifikasi ke Admin
        bot.send_message(ADMIN_ID, f"🔔 *NOTIFIKASI PESANAN*\n\n{message.text}\n\nID: {message.chat.id}", parse_mode="Markdown")
        
        bot.reply_to(message, "✅ *PESANAN DITERIMA!* \n\nAdmin kami sedang menuju lokasi Anda.", parse_mode="Markdown")
        print(f"Log: Pesanan masuk dari website!")
        
    elif "HALO" in text:
        bot.reply_to(message, "Halo! Ketik 'PESAN' untuk mulai atau gunakan website kami agar lebih cepat.")
    
    else:
        # Jika bukan pesanan website, teruskan chat biasa ke Admin agar bisa dibalas
        if message.chat.id != ADMIN_ID:
            bot.send_message(ADMIN_ID, f"📩 *CHAT BARU*\n{user_info}\nIsi: {message.text}\n\nID: {message.chat.id}")

print("Sistem Ayo Laundry Online...")
bot.polling(none_stop=True, skip_pending=True)