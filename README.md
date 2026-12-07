Penjelasan Struktur:

1. app.py: File ini isinya logika utama backend Flask buat ngatur routing halaman dan nerima data dari form login.

- from flask import Flask, render_template, request: Perintah buat ngambil fitur Flask, nampilin file template HTML, dan ngebaca data yang dikirim user.
- app = Flask(__name__): Buat bikin aplikasi Flask utamanya.
- @app.route("/", methods=["GET", "POST"]) & @app.route("/login", methods=["GET", "POST"]): Buat ngatur alamat halaman utama ("/") dan "/login" supaya bisa nampilin halaman (GET) sekaligus nerima kiriman data form (POST).
- if request.method == "POST": Pengecekan apakah user baru aja ngeklik tombol submit form lewat metode POST.
- username = request.form.get("username", "").strip() & password = request.form.get("password", "").strip(): Buat ngambil nilai inputan "username" dan "password" dari form lalu ngerapihin spasi berlebih di awal/akhir.
- render_template("index.html", status_login=status_login, username=username): Buat nampilin halaman index.html sambil ngirim data status login dan username ke tampilan web.
- if __name__ == "__main__": app.run(debug=True): Buat ngejalanin server Flask secara lokal biar bisa dicek langsung di browser.

2. templates/index.html: File ini tampilan halaman form login yang dilihat sama user di browser.

- <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">: Buat nyambungin file CSS dari folder static ke halaman HTML.
- <form method="POST" action="{{ url_for('login') }}">: Wadah form biar data di dalamnya dikirim pakai metode POST ke route login.
- <input type="text" id="username" name="username" ...> & <input type="password" id="password" name="password" ...>: Kolom input buat ngisi username dan password dari user.
- <button type="submit">Login</button>: Tombol buat ngirim data form login ke server Flask.
- {% if status_login %} ... {% endif %}: Blok Jinja2 buat nampilin kotak pesan status setelah form berhasil dikirim.

3. static/style.css: File ini buat ngatur tampilan atau gaya visual halaman login biar lebih menarik dan rapi.

- :root & body: Buat ngatur variabel warna, font, latar belakang gradasi, dan posisi kartu login di tengah layar.
- .card, .badge, h1, & .subtitle: Buat ngatur bentuk kartu, bayangan, badge judul, dan tipografi teks.
- .form-group, label, & input: Buat ngatur jarak antar kolom, ukuran label, border input, dan efek fokus pas diklik.
- button[type="submit"] & .result-box: Buat ngatur tampilan tombol gradient beserta efek hover, serta gaya kotak pesan status.