from flask import Flask, render_template

# Flask 애플리케이션 생성
app = Flask(__name__)

@app.route("/")
def index():
    """메인 페이지를 렌더링합니다."""
    # templates 폴더에 있는 index.html 파일을 사용자에게 보여줍니다.
    return render_template('index.html')

if __name__ == "__main__":
    # 애플리케이션을 실행합니다.
    # debug=True 모드는 개발 중 코드가 변경될 때 서버를 자동으로 재시작해줍니다.
    app.run(debug=True)
