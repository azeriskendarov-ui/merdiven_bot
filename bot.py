import math
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8555038359:AAHe-gYRAKeTyK2v-8CMnn7u_gkKLdKM37I"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "STAIR & RAILING CALCULATOR BOT\n"
        "------------------------------------\n"
        "Enter measurements separated by spaces:\n\n"
        "1) Quick Angle & Length:\n"
        "/calc [Height] [Length]\n"
        "Example: /calc 2000 2500\n\n"
        "2) Full Details:\n"
        "/calc [Height] [Length] [Railing_H] [Bottom_Gap] [Step_Count]\n"
        "Example: /calc 2000 2500 1000 100 12"
    )
    await update.message.reply_text(msg)

async def calc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        args = [float(x.replace(",", ".")) for x in context.args]
        
        if len(args) < 2:
            await update.message.reply_text("Error: Minimum 2 values required!\nExample: /calc 2000 2500")
            return

        height = args[0]
        length = args[1]

        slope_angle = math.degrees(math.atan2(height, length))
        cut_angle = 90.0 - slope_angle
        handrail_length = math.hypot(height, length)

        response = [
            "CALCULATION RESULTS",
            "------------------------------------",
            f"- Vertical Height: {height}",
            f"- Horizontal Length: {length}",
            f"- Stair Slope Angle: {slope_angle:.2f} deg",
            f"- Profile Cut Angle (Miter): {cut_angle:.2f} deg",
            f"- Handrail Net Length: {handrail_length:.2f} mm",
            f"- Vertical Post Cut Angle: {slope_angle:.2f} deg"
        ]

        if len(args) >= 3:
            response.append("------------------------------------")
            response.append(f"- Total Railing Height: {args[2]}")

        if len(args) >= 4:
            net_baluster_h = args[2] - args[3]
            response.append(f"- Bottom Floor Gap: {args[3]}")
            response.append(f"- Net Baluster/Bar Height: {net_baluster_h}")

        if len(args) >= 5:
            if args[4] > 0:
                riser = height / args[4]
                tread = length / args[4]
                response.append("------------------------------------")
                response.append(f"- Number of Steps: {int(args[4])} pcs")
                response.append(f"- 1 Step Riser (Vertical): {riser:.2f}")
                response.append(f"- 1 Step Tread (Horizontal): {tread:.2f}")
        response.append("------------------------------------")
        await update.message.reply_text("\n".join(response))

    except Exception:
        await update.message.reply_text("Error: Invalid input! Example: /calc 2000 2500")

if __name__ == "__main__":
    print("Bot is running... Ready for calculations.")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("calc", calc))
    app.add_handler(CommandHandler("hesapla", calc))
    app.run_polling()