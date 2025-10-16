import os
import threading
import webview
from flask import Flask, render_template, request, send_from_directory, url_for

# --- Flask app setup ---
base_dir = os.path.dirname(os.path.abspath(__file__))
template_dir = os.path.join(base_dir, "templates")
static_dir = os.path.join(base_dir, "static")
upload_dir = os.path.join(base_dir, "uploads")
os.makedirs(upload_dir, exist_ok=True)

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.config['UPLOAD_FOLDER'] = upload_dir

# --- Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files.get('file')
    if not file or file.filename == '':
        return render_template('index.html', error="Please select an image.")

    # Save file
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Placeholder result
    result = "Prediction: Normal (demo result)"

    # Pass only filename
    return render_template('index.html', result=result, image=file.filename)

# Serve uploaded files
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# --- Run Flask in background thread ---
def start_flask():
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)

# --- Main ---
if __name__ == '__main__':
    t = threading.Thread(target=start_flask, daemon=True)
    t.start()
    webview.create_window(
        "Pneumonia Detector",
        "http://127.0.0.1:5000",
        width=900,
        height=700,
        resizable=True
    )
    webview.start()
