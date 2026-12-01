import io
from pathlib import Path
from urllib.parse import quote, unquote
from uuid import uuid4

import streamlit as st
from minio import Minio
from minio.error import S3Error
from PIL import Image, UnidentifiedImageError

ENDPOINT = '127.0.0.1:9100'
BUCKET = 'photocloud-images'
MAX_BYTES = 10 * 1024 * 1024
FORMATS = {'JPEG': ('jpg', 'image/jpeg'), 'PNG': ('png', 'image/png'), 'WEBP': ('webp', 'image/webp')}

st.set_page_config(page_title='PhotoCloud', page_icon='📷', layout='wide')
st.title('📷 PhotoCloud')
st.caption('Galeri foto lokal • MinIO Object Storage & Streamlit')

with st.sidebar:
    st.header('Koneksi MinIO')
    st.code(ENDPOINT, language=None)
    st.caption(f'Bucket: {BUCKET}')
    username = st.text_input('Username', value='photoadmin')
    password = st.text_input('Password', type='password')
    st.caption('Gunakan akun MinIO individu. Password tidak disimpan di file aplikasi.')

if not username or not password:
    st.info('Masukkan username dan password MinIO di sidebar untuk memulai.')
    st.stop()

try:
    client = Minio(ENDPOINT, access_key=username, secret_key=password, secure=False)
    if not client.bucket_exists(BUCKET):
        st.error(f'Bucket {BUCKET} tidak ditemukan.')
        st.stop()
except Exception as exc:
    st.error(f'Koneksi MinIO gagal: {exc}')
    st.stop()

st.sidebar.success('Terhubung ke MinIO')


def read_metadata(stat):
    headers = {str(k).lower(): str(v) for k, v in (stat.metadata or {}).items()}
    return {key: unquote(headers.get('x-amz-meta-' + key, ''))
            for key in ('title', 'category', 'description', 'filename', 'resolution', 'format')}


def list_photos():
    photos = []
    for obj in client.list_objects(BUCKET, recursive=True):
        if obj.is_dir:
            continue
        stat = client.stat_object(BUCKET, obj.object_name)
        if not (stat.content_type or '').startswith('image/'):
            continue
        meta = read_metadata(stat)
        photos.append({'key': obj.object_name, 'size': stat.size,
                       'date': stat.last_modified, **meta})
    return sorted(photos, key=lambda p: p['date'], reverse=True)


def get_image(key):
    response = client.get_object(BUCKET, key)
    try:
        return response.read()
    finally:
        response.close()
        response.release_conn()


upload_tab, gallery_tab = st.tabs(['⬆️ Upload Foto', '🔎 Galeri & Pencarian'])

with upload_tab:
    st.subheader('Unggah foto baru')
    with st.form('upload', clear_on_submit=True):
        file = st.file_uploader('Pilih gambar (maks. 10 MB)', type=['jpg', 'jpeg', 'png', 'webp'])
        title = st.text_input('Judul foto', max_chars=100)
        category = st.text_input('Kategori', max_chars=60, placeholder='Contoh: Alam')
        description = st.text_area('Deskripsi', max_chars=250)
        submit = st.form_submit_button('Upload ke MinIO', type='primary')
    if submit:
        if file is None or not title.strip() or not category.strip():
            st.warning('Pilih gambar dan isi judul serta kategori.')
        elif file.size > MAX_BYTES:
            st.warning('Ukuran file melebihi 10 MB.')
        else:
            try:
                data = file.getvalue()
                with Image.open(io.BytesIO(data)) as image:
                    fmt = image.format
                    width, height = image.size
                    image.verify()
                if fmt not in FORMATS:
                    raise ValueError('Format gambar tidak didukung.')
                ext, mime = FORMATS[fmt]
                # ID unik mencegah foto bernama sama saling menimpa.
                object_name = f'{uuid4().hex}.{ext}'
                fields = {'title': title.strip(), 'category': category.strip(),
                          'description': description.strip(), 'filename': Path(file.name).name,
                          'resolution': f'{width} x {height}', 'format': fmt}
                # Header HTTP menggunakan ASCII; encode metadata Unicode agar aman.
                metadata = {key: quote(value, safe='') for key, value in fields.items()}
                if sum(len(k) + len(v) + 11 for k, v in metadata.items()) > 2000:
                    raise ValueError('Metadata terlalu panjang. Persingkat judul atau deskripsi.')
                client.put_object(BUCKET, object_name, io.BytesIO(data), len(data),
                                  content_type=mime, metadata=metadata)
                st.success('Foto dan metadata berhasil disimpan di MinIO.')
                st.caption(f'Object key: {object_name}')
            except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError) as exc:
                st.error(f'Gambar tidak dapat diproses: {exc}')
            except Exception as exc:
                st.error(f'Upload gagal: {exc}')

with gallery_tab:
    st.subheader('Galeri foto')
    query = st.text_input('Cari berdasarkan judul, kategori, deskripsi, atau nama file', placeholder='Contoh: pantai')
    try:
        photos = list_photos()
    except Exception as exc:
        st.error(f'Gagal membaca daftar objek: {exc}')
        st.stop()
    needle = query.strip().casefold()
    matches = [p for p in photos if not needle or any(needle in p[k].casefold()
               for k in ('title', 'category', 'description', 'filename'))]
    a, b, c = st.columns(3)
    a.metric('Total foto', len(photos))
    b.metric('Hasil pencarian', len(matches))
    c.metric('Total ukuran', f"{sum(p['size'] for p in photos) / 1024 / 1024:.2f} MB")
    if not matches:
        st.info('Tidak ada foto yang cocok.' if needle else 'Bucket masih kosong. Unggah foto terlebih dahulu.')
    for offset in range(0, len(matches), 3):
        for col, photo in zip(st.columns(3), matches[offset:offset+3]):
            with col:
                with st.container(border=True):
                    try:
                        st.image(get_image(photo['key']), width='stretch')
                    except Exception as exc:
                        st.warning(f'Gambar tidak dapat ditampilkan: {exc}')
                    st.subheader(photo['title'] or photo['filename'] or photo['key'])
                    st.caption(photo['category'] or 'Tanpa kategori')
                    st.write(photo['description'] or 'Tidak ada deskripsi.')
                    with st.expander('Metadata foto'):
                        st.write('Nama file:', photo['filename'] or '—')
                        st.write('Format:', photo['format'] or '—')
                        st.write('Resolusi:', photo['resolution'] or '—')
                        st.write('Ukuran:', f"{photo['size'] / 1024:.1f} KB")
                        st.write('Terakhir diubah (UTC):', photo['date'].strftime('%d-%m-%Y %H:%M:%S'))
                        st.write('Object key:', photo['key'])
