import os
from flask import Flask, render_template, request
import qrcode

app = Flask(__name__)

STATIC_DIR = os.path.join(app.root_path, 'static')
os.makedirs(STATIC_DIR, exist_ok=True)

@app.route("/", methods=['GET','POST'])
def index():
    qr_generated = False
    
    if request.method == 'POST':
        data = request.form.get("data")
        if data:
            qr = qrcode.QRCode(version=1, box_size=10, border=4)
            qr.add_data(data)
            qr.make(fit=True)
            
            img_path = os.path.join(STATIC_DIR, 'qr.png')
            img = qr.make_image(fill_color="black", back_color="white")
            img.save(img_path)
            
            qr_generated = True
    return render_template("index.html", qr_generated=qr_generated)

if __name__ == '__main__':
    app.run(debug=True)
    