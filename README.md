# 📸 PhotoCloud

**Local Photo Gallery & Metadata Management with MinIO Object Storage**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![MinIO](https://img.shields.io/badge/MinIO-C72E49?style=for-the-badge&logo=minio&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📖 About the Project

PhotoCloud merupakan aplikasi galeri foto lokal berbasis **MinIO Object Storage** dan **Streamlit** yang dikembangkan untuk memenuhi tugas mata kuliah **Kecerdasan Bisnis (Business Intelligence)**.

Aplikasi ini memungkinkan pengguna menyimpan gambar, mengelola metadata, serta mencari kembali gambar berdasarkan informasi yang tersimpan pada setiap objek.

## ✨ Features

| Fitur | Deskripsi |
| :--- | :--- |
| 📤 Upload Foto | Mengunggah gambar langsung ke MinIO Object Storage |
| 🏷️ Metadata | Menyimpan judul, kategori, dan deskripsi foto |
| 🖼️ Image Processing | Membaca format, resolusi, dan ukuran gambar |
| 📁 Galeri Foto | Menampilkan koleksi gambar dari MinIO |
| 🔍 Pencarian | Mencari gambar berdasarkan metadata dan nama file |
| 💾 Data Persistence | Mempertahankan data setelah restart container |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Pengguna] <--> B[Streamlit Interface]
    B <--> C[MinIO Python SDK]
    C <--> D[MinIO Object Storage]
    D --> E[Bucket: photocloud-images]
    E --> F[File Gambar]
    E --> G[Custom Metadata]
    D <--> H[Docker Volume]
```

## 🛠️ Tech Stack

| Teknologi | Fungsi |
| :--- | :--- |
| Python 3.13 | Bahasa pemrograman |
| Streamlit | Interface aplikasi |
| MinIO | Object Storage |
| MinIO Python SDK | Integrasi Python dengan MinIO |
| Pillow | Validasi dan pengolahan gambar |
| Docker Desktop | Menjalankan MinIO Server |
| Git & GitHub | Version control dan dokumentasi |

## 📂 Project Structure

```text
photocloud-minio/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Installation & Setup

### 1. Menjalankan MinIO

Pastikan Docker Desktop sudah aktif dan Docker image MinIO tersedia.

Jalankan perintah berikut menggunakan Git Bash:

```bash
docker run -d --pull=never \
  --name photocloud-minio \
  -p 127.0.0.1:9100:9000 \
  -p 127.0.0.1:9101:9001 \
  -e MINIO_ROOT_USER=photoadmin \
  -e MINIO_ROOT_PASSWORD=YOUR_PASSWORD \
  -v photocloud-data:/data \
  minio/minio:latest \
  server /data --console-address ":9001"
```

> Ganti `YOUR_PASSWORD` dengan password sendiri, minimal 8 karakter. Konfigurasi ini menggunakan Docker image MinIO yang sudah tersedia secara lokal.

Jika container sudah dibuat sebelumnya, cukup jalankan:

```bash
docker start photocloud-minio
```

### 2. Membuat Bucket

1. Buka MinIO Console melalui http://localhost:9101.
2. Login menggunakan kredensial MinIO.
3. Klik **Create Bucket**.
4. Masukkan nama `photocloud-images`.
5. Biarkan akses bucket dalam kondisi **PRIVATE**.

### 3. Clone Repository

```bash
git clone https://github.com/lisaryuna/photocloud-minio.git
cd photocloud-minio
```

### 4. Virtual Environment

```bash
python -m venv .venv
source .venv/Scripts/activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run Application

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Buka aplikasi melalui:

**http://127.0.0.1:8501**

Masukkan username dan password MinIO melalui sidebar aplikasi.

## ⚙️ System Configuration

| Komponen | Konfigurasi |
| :--- | :--- |
| MinIO API | `127.0.0.1:9100` |
| MinIO Console | `localhost:9101` |
| Streamlit | `127.0.0.1:8501` |
| Container | `photocloud-minio` |
| Bucket | `photocloud-images` |
| Docker Volume | `photocloud-data` |
| Bucket Access | `PRIVATE` |

## 🧪 Testing Results

| Pengujian | Status |
| :--- | :---: |
| Koneksi Streamlit dengan MinIO | ✅ Passed |
| Upload gambar | ✅ Passed |
| Penyimpanan metadata | ✅ Passed |
| Menampilkan galeri foto | ✅ Passed |
| Pencarian berdasarkan judul | ✅ Passed |
| Pencarian berdasarkan kategori | ✅ Passed |
| Pencarian kata kunci tidak ditemukan | ✅ Passed |
| Pencarian tanpa kata kunci | ✅ Passed |
| Persistensi data setelah restart | ✅ Passed |

Seluruh pengujian tersebut berhasil dilakukan pada lingkungan lokal menggunakan tiga objek gambar yang tersimpan di MinIO.

## 💡 Business Intelligence Insight

Object Storage dapat dimanfaatkan sebagai infrastruktur penyimpanan data tidak terstruktur (*unstructured data*), seperti gambar, video, dan dokumen.

Penggunaan metadata membantu proses pengorganisasian, pencarian, serta pengambilan informasi untuk mendukung kebutuhan analisis data dalam Business Intelligence.

Pada implementasi PhotoCloud, pencarian dilakukan dengan membaca metadata setiap objek. Untuk pengelolaan data berskala besar, mekanisme pencarian dapat dikembangkan menggunakan indeks tambahan.

## 👤 Author

**Noor Khalisa**

Mata Kuliah: Kecerdasan Bisnis (Business Intelligence)

---

<p align="center">
  <b>PhotoCloud</b><br>
  Built with Python, Streamlit, MinIO & Docker.
</p>
