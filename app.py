from flask import Flask, render_template

app = Flask(__name__)

# 2025年度過去問のダミーデータ（実際はデータベースから取得します）
questions = [
    {
        "id": 1,
        "question_text": "システムの<ruby>可用性<rt>かようせい</rt></ruby>を高めるための手法として、適切なものはどれか。",
        "options": ["フォールトトレラント", "フェールセーフ", "フールプルーフ", "フォールトアボイダンス"],
        "answer": "フォールトトレラント"
    },
    {
        "id": 2,
        "question_text": "情報セキュリティにおける<ruby>CIA<rt>シーアイエー</rt></ruby>のうち、機密性（<ruby>Confidentiality<rt>コンフィデンシャリティ</rt></ruby>）を脅かす攻撃はどれか。",
        "options": ["DoS攻撃", "盗聴", "改ざん", "ランサムウェアによる暗号化"],
        "answer": "盗聴"
    }
]

@app.route('/')
def index():
    return render_template('index.html', questions=questions)

if __name__ == '__main__':
    app.run(debug=True)
