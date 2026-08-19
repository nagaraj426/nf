from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>User Form</title>
</head>
<body>
    <h2>Enter Your Details</h2>
    <form method="POST">
        <label>Name:</label><br>
        <input type="text" name="name" required><br><br>
        <label>Department:</label><br>
        <input type="text" name="department" required><br><br>
        <button type="submit">Submit</button>
    </form>

    {% if name and department %}
        <h3>Submitted Details:</h3>
        <p><strong>Name:</strong> {{ name }}</p>
        <p><strong>Department:</strong> {{ department }}</p>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    name = None
    department = None
    if request.method == 'POST':
        name = request.form.get('name')
        department = request.form.get('department')
    return render_template_string(HTML_TEMPLATE, name=name, department=department)

if __name__ == '__main__':
    app.run()