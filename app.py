import streamlit as st
from PIL import Image

st.set_page_config(page_title="Shawn Mendes Fanpage", page_icon="🎤")

st.title("🎸 Shawn Mendes Informational Website")
st.write("Selamat datang! Website ini menyajikan informasi seputar penyanyi favorit kita, Shawn Mendes. Dibuat menggunakan Python.")

st.markdown("---") 

st.header("📋 Profil Singkat")
st.write("""
* **Nama Lengkap:** Shawn Peter Raul Mendes
* **Tanggal Lahir:** 8 Agustus 1998
* **Asal:** Pickering, Ontario, Kanada
* **Instrumen:** Vokal, Gitar, Piano
""")

st.subheader("🎵 Lagu-Lagu Hits")
st.write("""
Beberapa lagu Shawn Mendes yang paling terkenal di antaranya:
1. *Treat You Better*
2. *There's Nothing Holdin' Me Back*
3. *Señorita*
4. *Stitches*
""")

st.markdown("---") 

st.header("📸 Unggah Foto Shawn Mendes Pilihanmu")
st.write("Kamu bisa memasukkan foto Shawn Mendes favoritmu di bawah ini untuk ditampilkan ke dalam website:")

file_foto = st.file_uploader("Pilih file gambar dari laptop kamu...", type=["jpg", "jpeg", "png"])

if file_foto is not None:
    gambar = Image.open(file_foto)
    st.image(gambar, caption='Foto Shawn Mendes yang kamu unggah', use_container_width=True)
    st.success("Yeay! Fotonya berhasil muncul di website.")