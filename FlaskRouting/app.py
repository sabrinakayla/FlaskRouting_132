from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    status_login = None
    username = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if username and password:
            status_login = f"Berhasil mengirim form login untuk pengguna: {username}"
        else:
            status_login = "Harap isi username dan password terlebih dahulu."

    return render_template(
        "index.html",
        status_login=status_login,
        username=username,
    )


if __name__ == "__main__":
    app.run(debug=True)