from flask import Flask
import socket

app = Flask(__name__)

def get_machine_ip():
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    return ip_address

@app.route("/")
def home():
    ip = get_machine_ip()
    return f"Machine IP Address: {ip}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8005)
