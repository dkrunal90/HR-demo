# app.py

from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>HR Agent</title>
    <style>
        body {
            font-family: Arial;
            max-width: 800px;
            margin: 40px auto;
        }

        textarea {
            width: 100%;
            height: 100px;
        }

        button {
            background: #0078D4;
            color: white;
            border: none;
            padding: 10px 20px;
            cursor: pointer;
        }

        .response {
            margin-top: 20px;
            padding: 15px;
            background: #f3f3f3;
            border-radius: 8px;
        }
    </style>
</head>
<body>

<h1>HR Agent Demo</h1>

<form method="post">
    <textarea name="question" placeholder="Ask an HR question"></textarea>
    <br><br>
    <button type="submit">Submit</button>
</form>

{% if question %}
<div class="response">
    <b>Your Question:</b><br>
    {{question}}

    <hr>

    <b>HR Agent Response:</b><br>
    Thank you for your question. This is a demo response.
</div>
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""

    if request.method == "POST":
        question = request.form.get("question")

    return render_template_string(
        HTML,
        question=question
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)