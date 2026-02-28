from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Cloud Computing Project</h1>
    <h2>Student Portal Hosted on Microsoft Azure</h2>
    <p>This web application is deployed using Azure Cloud Platform.</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)