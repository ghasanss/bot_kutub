from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "9250706499:AAFDJGAdWnuYU1Yaxzyd9qKQ0Z7GpoexTgo"

DATA = {
    "sem1": {
        "name": "السمستر الاول",
        "subjects": {
            "حسبان": ["1حسبان .pptx","2حسبان .pptx","3حسبان .pptx","4حسبان .pptx","5حسبان .pptx","6حسبان .pptx","7حسبان .pptx","8حسبان .pptx","9حسبان .pptx","10حسبان .pptx"],
            "جبر": ["جبر+هندسة 1.pptx","جبر+هندسة 2.pptx","جبر+هندسة 3.pptx","جبر+هندسة 4.pptx","جبر+هندسة 5.pptx","جبر+هندسة 6.pptx","جبر+هندسة 7.pptx","جبر+هندسة 8.pptx","جبر+هندسة 9.pptx","جبر+هندسة 10.pptx"],
            "فيزياء": ["lect. 1 units, quantites and vectors.pdf","Lect. 2 Newtons laws.pptx","lect. 3 Accelaration.pptx","lect. 4 Energy.pptx","Lecture 3-1.pptx","lecture 4.pptx","Lecture 6_Heat_2024.pdf","lectuer 6&7.pptx"],
            "كيمياء": ["11كيمياء عامة اولى.pptx"],
            "إنجليزي": ["Academic_English_semester_1_2023.pdf"],
        }
    },
    "sem2": {
        "name": " السمستر",
        "subjects": {
            "حسبان": [],
            "لغة انجليزية": ["1.lecture 2.docx","At the zoo.docx","Do you know how to use comparative adjectives like.docx","Adjectives describe or modify nouns.docx","plural nouns.docx","Suffixes.docx","Scientific English Task 1.docx","Prefixes.docx","lecture 1.1.docx"],
            "حاسوب ولغة برمجة": [],
            "فيزياء": ["lect. 1 Electric Force (1).pdf","lect. 2 Electric Field.pdf","lect. 3 Electric Potential.pdf","lect. 4 Electric current.pdf","lect. 5 Capacitance.pdf","lect. 6 Emf And Terminal V.pdf","lect. 7 Capacitor Circuits.pdf","lect. 8.0 Magnetism.pdf","lect. 9.0 Light.pdf"],
            "جبر خطي": [],
        }
    }
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("سمستر ون", callback_data="sem1")],[InlineKeyboardButton("سمستر تو", callback_data="sem2")]]
    await update.message.reply_text("اختر السمستر:", reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data in ["sem1", "sem2"]:
        keyboard = [[InlineKeyboardButton(name, callback_data=f"sub_{data}_{name}")] for name in DATA[data]["subjects"]]
        keyboard.append([InlineKeyboardButton("رجوع", callback_data="back")])
        await query.edit_message_text(f"مواد {DATA[data]['name']}:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif data.startswith("sub_"):
        _, sem, subject = data.split("_", 2)
        files = DATA[sem]["subjects"][subject]
        if not files:
            await query.edit_message_text(f"{subject}: المادة دي فيديوهات فقط")
            return
        await query.edit_message_text(f"كتب {subject}: جاري الارسال...")
        for f in files:
            await query.message.reply_document(document=open(f, "rb"), caption=f)
    elif data == "back":
        keyboard = [[InlineKeyboardButton("سمستر ون", callback_data="sem1")],[InlineKeyboardButton("سمستر تو", callback_data="sem2")]]
        await query.edit_message_text("اختر السمستر:", reply_markup=InlineKeyboardMarkup(keyboard))

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
