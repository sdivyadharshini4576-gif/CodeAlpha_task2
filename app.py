from flask import Flask, render_template_string
import subprocess
import sys

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Secure Coding Review</title>
<style>
body {
    font-family: Arial;
    background: #101827;
    color: white;
    text-align: center;
    padding: 40px;
}
.container {
    background: #1e293b;
    padding: 30px;
    border-radius: 12px;
    max-width: 700px;
    margin: auto;
}
button {
    background: #16a34a;
    color: white;
    padding: 12px 25px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
}
pre {
    background: #0b1120;
    padding: 20px;
    text-align: left;
    white-space: pre-wrap;
    border-radius: 8px;
}
</style>
</head>
<body>
<div class="container">
<h1>Secure Coding Review</h1>
<p>Python Security Vulnerability Scanner</p>
<form method="POST">
<button type="submit">Run Security Scan</button>
</form>
{% if result %}
<h2>Scan Results</h2>
<pre>{{ result }}</pre>
{% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if sys.modules.get("flask"):
        if __import__("flask").request.method == "POST":
            process = subprocess.run(
                [sys.executable, "main.py", "sample_app.py"],
                capture_output=True, text=True
            )
            result = process.stdout or process.stderr

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=False)
    