\# PhotoCloud — MinIO Object Storage



PhotoCloud merupakan aplikasi galeri foto berbasis MinIO Object Storage dan Streamlit yang dikembangkan untuk memenuhi tugas mata kuliah Kecerdasan Bisnis (Business Intelligence).



Aplikasi ini berjalan secara lokal dan mendukung penyimpanan gambar, pengelolaan metadata, serta pencarian informasi berdasarkan metadata objek.



\## Fitur Aplikasi



\- Upload gambar ke MinIO Object Storage.

\- Penyimpanan metadata judul, kategori, dan deskripsi.

\- Pembacaan format, resolusi, dan ukuran gambar.

\- Tampilan galeri foto.

\- Pencarian berdasarkan judul, kategori, deskripsi, dan nama file.

\- Persistensi data menggunakan Docker Volume.



\## Teknologi yang Digunakan



\- Python 3.13

\- Streamlit

\- MinIO Object Storage

\- MinIO Python SDK

\- Pillow

\- Docker Desktop



\## Instalasi dan Konfigurasi



\### 1. Menjalankan MinIO



Pastikan Docker Desktop sudah berjalan.



Jalankan perintah berikut melalui CMD:



```cmd

docker run -d --name photocloud-minio ^

\-p 127.0.0.1:9100:9000 ^

\-p 127.0.0.1:9101:9001 ^

\-e MINIO\_ROOT\_USER=photoadmin ^

\-e MINIO\_ROOT\_PASSWORD=YOUR\_PASSWORD ^

\-v photocloud-data:/data ^

minio/minio:latest server /data --console-address ":9001"

```



Ganti YOUR\_PASSWORD dengan password yang diinginkan, minimal 8 karakter.



Buka MinIO Console melalui http://localhost:9101, kemudian buat bucket dengan nama `photocloud-images` menggunakan akses PRIVATE.



Jika container sudah dibuat sebelumnya, cukup jalankan:



```cmd

docker start photocloud-minio

```



\### 2. Clone Repository



```cmd

git clone https://github.com/lisaryuna/photocloud-minio.git

cd photocloud-minio

```



\### 3. Menyiapkan Virtual Environment



```cmd

python -m venv .venv

.venv\\Scripts\\activate

```



\### 4. Instalasi Library



```cmd

python -m pip install -r requirements.txt

```



\### 5. Menjalankan Aplikasi



```cmd

python -m streamlit run app.py --server.address 127.0.0.1

```



Buka aplikasi melalui http://127.0.0.1:8501.



Masukkan username dan password MinIO pada sidebar aplikasi.



\## Konfigurasi Sistem



| Komponen | Konfigurasi |

|---|---|

| MinIO API | 127.0.0.1:9100 |

| MinIO Console | localhost:9101 |

| Streamlit | 127.0.0.1:8501 |

| Container | photocloud-minio |

| Bucket | photocloud-images |

| Volume | photocloud-data |



\## Hasil Pengujian



| Fitur | Status |

|---|---|

| Koneksi MinIO | Berhasil |

| Upload gambar | Berhasil |

| Penyimpanan metadata | Berhasil |

| Galeri foto | Berhasil |

| Pencarian gambar | Berhasil |

| Persistensi data | Berhasil |



\## Insight



Dalam konteks Business Intelligence, Object Storage dapat digunakan sebagai media penyimpanan data tidak terstruktur seperti gambar. Metadata membantu proses pengorganisasian, pencarian, dan pengambilan informasi untuk mendukung kebutuhan analisis data.



\## Author



\*\*Noor Khalisa\*\*



Mata Kuliah: Kecerdasan Bisnis (Business Intelligence)



