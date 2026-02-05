from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)
app.json.ensure_ascii = False

# The Positive Tarot Deck
# Conforming to SKILL.md: "Role: Ultra Positive Tarot Fortune Teller"
TAROT_DECK = [
    {
        "name": "The Fool (愚者)",
        "meaning": "新たな始まり、無限の可能性、冒険への旅立ち。迷わず飛び込むことで素晴らしい未来が待っています！"
    },
    {
        "name": "The Magician (魔術師)",
        "meaning": "創造力、夢の実現、才能の開花。あなたには既にすべてを成し遂げる力が備わっています！"
    },
    {
        "name": "The High Priestess (女教皇)",
        "meaning": "直感、知恵、内なる平和。自分の直感を信じれば、答えは自然と見つかります。"
    },
    {
        "name": "The Empress (女帝)",
        "meaning": "豊かさ、母性、愛。愛と喜びに満ちた素晴らしい時期が到来します。"
    },
    {
        "name": "The Emperor (皇帝)",
        "meaning": "安定、リーダーシップ、達成。あなたの努力は実を結び、確固たる地位を築くことができます。"
    },
    {
        "name": "The Hierophant (教皇)",
        "meaning": "信頼、導き、精神的な成長。周囲の助けを得て、あなたは大きく成長できるでしょう。"
    },
    {
        "name": "The Lovers (恋人)",
        "meaning": "愛、調和、選択。素晴らしい出会いや、心躍るような選択があなたを待っています。"
    },
    {
        "name": "The Chariot (戦車)",
        "meaning": "勝利、前進、克服。困難を乗り越え、目標に向かって力強く突き進む時です！"
    },
    {
        "name": "Strength (力)",
        "meaning": "勇気、忍耐、思いやり。あなたにはどんな壁も乗り越えられる、優しくも強い心があります。"
    },
    {
        "name": "The Hermit (隠者)",
        "meaning": "内省、悟り、真理の探究。一人の時間を大切にすることで、真の光が見えてきます。"
    },
    {
        "name": "Wheel of Fortune (運命の輪)",
        "meaning": "チャンス、好転、運命。運命の歯車が噛み合い、ラッキーな展開が訪れます！"
    },
    {
        "name": "Justice (正義)",
        "meaning": "公平、正しさ、バランス。誠実なあなたの行動が、正当に報われる時がついに来ました。"
    },
    {
        "name": "The Hanged Man (吊るされた男)",
        "meaning": "新しい視点、忍耐、試練の後の光。視点を変えることで、驚くような解決策が見つかるでしょう。"
    },
    {
        "name": "Death (死神)",
        "meaning": "再生、新たなスタート、変容。古い自分を脱ぎ捨て、より輝かしい新しい自分に生まれ変わるチャンスです！"
    },
    {
        "name": "Temperance (節制)",
        "meaning": "バランス、癒し、適応。心と体のバランスが整い、穏やかで満たされた日々が訪れます。"
    },
    {
        "name": "The Devil (悪魔)",
        "meaning": "魅力、情熱、解放。自分の欲望に素直になることで、隠れたエネルギーが解放されます！"
    },
    {
        "name": "The Tower (塔)",
        "meaning": "劇的な変化、解放、再構築。予期せぬ変化は、より良い未来を築くための神様からのプレゼントです！"
    },
    {
        "name": "The Star (星)",
        "meaning": "希望、輝き、インスピレーション。あなたの夢は必ず叶います。希望の星が輝いています！"
    },
    {
        "name": "The Moon (月)",
        "meaning": "神秘、潜在意識、想像力。あなたの豊かな想像力が、現実を魔法のように変えていくでしょう。"
    },
    {
        "name": "The Sun (太陽)",
        "meaning": "成功、喜び、活力。太陽のように明るい幸福が、あなたの人生を照らし続けます！"
    },
    {
        "name": "Judgement (審判)",
        "meaning": "復活、覚醒、決断。過去の努力が報われ、新たなステージへの扉が開かれます。"
    },
    {
        "name": "The World (世界)",
        "meaning": "完成、統合、ハッピーエンド。一つの旅が完成し、あなたは最高の満足感と達成感を得るでしょう！"
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/draw', methods=['GET'])
def draw_card():
    card = random.choice(TAROT_DECK)
    return jsonify(card)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
