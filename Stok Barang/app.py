
from flask import Flask, request, jsonify, send_from_directory, Response
import csv
import io
import json
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_NAME = Path(__file__).with_name("barang.db")


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS barang (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kode TEXT NOT NULL UNIQUE,
                nama TEXT NOT NULL,
                kategori TEXT NOT NULL,
                stok INTEGER NOT NULL DEFAULT 0 CHECK(stok >= 0),
                harga REAL NOT NULL DEFAULT 0 CHECK(harga >= 0)
            )
        """)


@app.route("/")
def halaman_utama():
    return send_from_directory(".", "index.html")


@app.route("/api/barang", methods=["GET"])
def lihat_barang():
    return jsonify(ambil_data_barang())


def ambil_data_barang():
    q = request.args.get("q", "").strip()
    kategori = request.args.get("kategori", "").strip()

    sql = "SELECT * FROM barang WHERE 1=1"
    params = []
    if q:
        sql += " AND (kode LIKE ? OR nama LIKE ? OR kategori LIKE ?)"
        params.extend([f"%{q}%", f"%{q}%", f"%{q}%"])
    if kategori:
        sql += " AND kategori = ?"
        params.append(kategori)

    sql += " ORDER BY nama COLLATE NOCASE"
    with get_db_connection() as conn:
        rows = conn.execute(sql, params).fetchall()
    return [dict(row) for row in rows]


@app.route("/api/export/csv", methods=["GET"])
def export_csv():
    data = ambil_data_barang()
    output = io.StringIO(newline="")

    # BOM membantu Excel membaca UTF-8, sedangkan sep=; membuat Excel
    # dengan pengaturan regional Indonesia memisahkan data ke kolom.
    output.write("\ufeff")
    output.write("sep=;\r\n")

    writer = csv.writer(output, delimiter=";", lineterminator="\r\n")
    writer.writerow([
        "ID", "Kode Barang", "Nama Barang", "Kategori", "Stok", "Harga"
    ])

    for barang in data:
        writer.writerow([
            barang.get("id", ""),
            barang.get("kode", ""),
            barang.get("nama", ""),
            barang.get("kategori", ""),
            barang.get("stok", 0),
            barang.get("harga", 0),
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="data_stok_barang.csv"'}
    )

@app.route("/api/export/json", methods=["GET"])
def export_json():
    data = ambil_data_barang()
    isi = json.dumps(data, ensure_ascii=False, indent=4)
    return Response(
        isi,
        mimetype="application/json; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="data_stok_barang.json"'}
    )


@app.route("/api/barang", methods=["POST"])
def tambah_barang():
    data = request.get_json(silent=True) or {}
    kode = str(data.get("kode", "")).strip()
    nama = str(data.get("nama", "")).strip()
    kategori = str(data.get("kategori", "")).strip()

    try:
        stok = int(data.get("stok", 0))
        harga = float(data.get("harga", 0))
    except (TypeError, ValueError):
        return jsonify({"pesan": "Stok dan harga harus berupa angka."}), 400

    if not kode or not nama or not kategori:
        return jsonify({"pesan": "Kode, nama, dan kategori wajib diisi."}), 400
    if stok < 0 or harga < 0:
        return jsonify({"pesan": "Stok dan harga tidak boleh negatif."}), 400

    try:
        with get_db_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO barang (kode, nama, kategori, stok, harga) VALUES (?, ?, ?, ?, ?)",
                (kode, nama, kategori, stok, harga)
            )
            barang_id = cursor.lastrowid
    except sqlite3.IntegrityError:
        return jsonify({"pesan": "Kode barang sudah digunakan."}), 409

    return jsonify({"pesan": "Barang berhasil ditambahkan.", "id": barang_id}), 201


@app.route("/api/barang/<int:barang_id>", methods=["PUT"])
def ubah_barang(barang_id):
    data = request.get_json(silent=True) or {}
    kode = str(data.get("kode", "")).strip()
    nama = str(data.get("nama", "")).strip()
    kategori = str(data.get("kategori", "")).strip()

    try:
        stok = int(data.get("stok", 0))
        harga = float(data.get("harga", 0))
    except (TypeError, ValueError):
        return jsonify({"pesan": "Stok dan harga harus berupa angka."}), 400

    if not kode or not nama or not kategori:
        return jsonify({"pesan": "Kode, nama, dan kategori wajib diisi."}), 400
    if stok < 0 or harga < 0:
        return jsonify({"pesan": "Stok dan harga tidak boleh negatif."}), 400

    try:
        with get_db_connection() as conn:
            cursor = conn.execute("""
                UPDATE barang
                SET kode = ?, nama = ?, kategori = ?, stok = ?, harga = ?
                WHERE id = ?
            """, (kode, nama, kategori, stok, harga, barang_id))
            if cursor.rowcount == 0:
                return jsonify({"pesan": "Barang tidak ditemukan."}), 404
    except sqlite3.IntegrityError:
        return jsonify({"pesan": "Kode barang sudah digunakan oleh barang lain."}), 409

    return jsonify({"pesan": "Data barang berhasil diperbarui."})


@app.route("/api/barang/<int:barang_id>", methods=["DELETE"])
def hapus_barang(barang_id):
    with get_db_connection() as conn:
        cursor = conn.execute("DELETE FROM barang WHERE id = ?", (barang_id,))
        if cursor.rowcount == 0:
            return jsonify({"pesan": "Barang tidak ditemukan."}), 404
    return jsonify({"pesan": "Barang berhasil dihapus."})


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
