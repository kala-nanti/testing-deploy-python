from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Konfigurasi SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///absensi.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Model database
class Absensi(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    nim = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), nullable=False)

# Buat tabel jika belum ada
with app.app_context():
    db.create_all()

# Rute utama untuk menampilkan semua data (READ)
@app.route('/')
def index():
    absensi = Absensi.query.all()
    return render_template('index.html', absensi=absensi)

# Route untuk menambah data (CREATE)
# Fungsi 'add' ini yang dicari oleh url_for('add')
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        # Ambil data dari form
        nama = request.form['nama']
        nim = request.form['nim']
        status = request.form['status']

        # Buat objek data baru dan simpan ke database
        new_data = Absensi(nama=nama, nim=nim, status=status)
        db.session.add(new_data)
        db.session.commit()

        # Kembali ke halaman utama
        return redirect(url_for('index'))
    
    # Jika metodenya GET, tampilkan halaman form tambah data
    return render_template('add.html')

# Route untuk mengedit data (UPDATE)
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    # Diperbaiki: get_or_4_04 -> get_or_404
    absen = Absensi.query.get_or_404(id)
    if request.method == 'POST':
        absen.nama = request.form['nama']
        absen.nim = request.form['nim']
        absen.status = request.form['status']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit.html', absen=absen)

# Route untuk menghapus data (DELETE)
@app.route('/delete/<int:id>')
def delete(id):
    # Diperbaiki: get_or_4_04 -> get_or_404
    absen = Absensi.query.get_or_404(id)
    db.session.delete(absen)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)

