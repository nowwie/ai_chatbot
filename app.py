from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os, random


app = Flask(__name__)
CORS(app)

# Load API Key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").lower()

    mood_responses = {

        "😡": [
            "Aku lihat Mama sedang marah 😡. Ceritakan, apa yang bikin Mama kesal?",
            "Marah itu wajar kok, Mama. Kadang kita butuh meluapkan emosi 😤",
            "Aku paham, Mama. Lagi ada yang bikin emosi ya? 🤗"
        # ],
        # "marah": [
        #     "Aku dengar Mama sedang marah 😡. Ceritain ya, apa penyebabnya?",
        #     "Marah itu tanda Mama butuh didengar. Aku siap dengerin 🤍",
        #     "Kalau Mama marah, coba tarik napas dulu ya 😌"
        ],
        "😭": [
            "Sepertinya Mama sedang sedih 😭. Apa yang membuat Mama merasa begitu?",
            "Aku di sini untuk Mama. Sedih itu manusiawi banget 😢",
            "Peluk jauh untuk Mama 🤗. Mau cerita lebih banyak?"
        ],
        # "sedih": [
        #     "Aku ikut merasakan kesedihan Mama 😢. Ceritakan kalau mau ya.",
        #     "Sedih itu bukan kelemahan, Mama ❤️",
        #     "Kadang nangis bisa bikin hati lega 😭"
        # ],
        "😴": [
            "Mama terlihat lelah 😴. Jangan lupa istirahat ya.",
            "Kalau sempat, coba rebahan sebentar ya Mama 😌",
            "Tubuh Mama butuh energi, jangan dipaksa ya ❤️"
        ],
        # "lelah": [
        #     "Istirahat sebentar ya Mama, biar lebih segar kembali 😌",
        #     "Aku ngerti banget, capek itu wajar 😴",
        #     "Mama butuh recharge energi ❤️"
        # ],
        "😔": [
            "Sepertinya Mama lagi murung 😔. Aku di sini untuk dengerin Mama.",
            "Murung itu bisa berat, tapi Mama nggak sendirian 🤍",
            "Pelan-pelan ya Mama, aku siap nemenin 💕"
        ],


        "🤔": [
            "Mama lagi bingung ya 🤔. Mau cerita soal apa?",
            "Kalau bingung, coba ceritakan perlahan biar kita cari jalan bareng 😊",
            "Bingung itu tanda Mama lagi mikir keras. Aku dengerin ya ❤️"
        ],
        # "bingung": [
        #     "Kalau Mama bingung, coba ceritakan, mungkin aku bisa bantu luruskan.",
        #     "Aku siap bantu, Mama. Ceritakan kebingungannya 🤔",
        #     "Kadang ngomongin kebingungan bisa bikin lega ✨"
        # ],

        "😊": [
            "Ikut senang mendengarnya 😊. Apa yang bikin Mama bahagia hari ini?",
            "Bahagia Mama juga bikin aku senang banget ✨",
            "Senangnya denger kabar baik dari Mama 🤗"
        ],
        # "senang": [
        #     "Wah, senang banget Mama merasa bahagia hari ini ✨",
        #     "Bahagia Mama adalah hadiah terbaik ❤️",
        #     "Yay, ikut happy juga 😍"
        # ],
        "😍": [
            "Wah Mama lagi berbunga-bunga nih 😍. Apa yang bikin Mama merasa begitu?",
            "Bahagia Mama bikin dunia jadi lebih indah ❤️",
            "Semoga perasaan indah ini selalu ada untuk Mama ✨"
        ],
        "❤️": [
            "Penuh cinta ya Mama ❤️. Semoga perasaan hangat ini terus menemani.",
            "Kasih sayang Mama luar biasa 🤍",
            "Love banget buat Mama 💕"
        ],
        "😘": [
            "Mwah! Kirim cium sayang balik ke Mama 😘",
            "Manis banget Mama 😍",
            "Ikut happy dapet vibes penuh cinta dari Mama 💕"
        ],
        "✨": [
            "Mama penuh energi positif ✨",
            "Semoga harimu makin bercahaya 🌸",
            "Indah banget mendengar kabar baik ini 🌟"
        ],
        "🎉": [
            "Wah ada kabar gembira nih 🎉",
            "Selamat Mama! Aku ikutan bangga 🥳",
            "Semoga selalu banyak momen bahagia 🎊"
        ],
        "🙏": [
            "Terima kasih Mama 🙏. Aku juga bersyukur bisa nemenin Mama.",
            "Sikap syukur Mama luar biasa ✨",
            "Doa terbaik untuk Mama selalu 🤍"
        ]
    }

    
    for key, responses in mood_responses.items():
        if key in user_message:
            return jsonify({"response": random.choice(responses)})

    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = f"""
    Kamu adalah AI pendamping ibu setelah melahirkan.
    Tugasmu: pahami pesan Mama, jawab dengan empati, beri dukungan emosional.
    Jangan bahas hal di luar konteks postpartum. Deteksi gejala babyblue, postpartum depression, anxiety, jika terlalu parah arahkan ke profesional.
    Gunakan bahasa santai, ramah, penuh empati, seperti teman dekat.

    Pesan ibu: {user_message}
    """
    response = model.generate_content(prompt)
    return jsonify({"response": response.text})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
