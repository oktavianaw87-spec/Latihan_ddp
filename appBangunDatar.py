import streamlit as st
import math

#halaman utama 
st.title('aplikasi perhitungan luas bangun datar')
st.header('buatan anak SI')

menu = st.sidebar.selectbox('Menu',['luas persegi','luas segitiga','luas lingkaran'])
if menu == 'luas persegi':
    st.write('halaman untuk menghitung luas persegi')
    st.image('https://awsimages.detik.net.id/community/media/visual/2022/11/09/keliling-persegi_169.jpeg?w=600&q=90', caption='gambar persegi')
    def luasPersegi(a):
        return a*a
    sisi = st.number_input('Silahkan Masukkan Sisi',min_value=0)

    if st.button('hitung'):
        luas = luasPersegi
        st.success(f'luas persegi adalah {luas}')

elif menu == 'luas segitiga':
    st.write('halaman untuk menghitung luas segitiga') 
    st.image('https://fti.ars.ac.id/img-blog/cara-mengitung-luas-segitiga-dengan-bahasa-pemograman-c', caption='gambar segitiga')
    alas=st.number_input('Silahkan Masukkan Alas',min_value=0)
    tinggi=st.number_input('Silahkan Masukan Tinggi',min_value=0)

    if st.button('hitung'):
        luas = (alas*tinggi)/2
        st.success(f'luas segitiga adalah {luas}')

elif menu == 'luas lingkaran':
    st.write('halaman untuk menghitung luas lingkaran')   
    st.image('https://thumb.viva.co.id/media/frontend/thumbs3/2022/04/11/6253bd91b52f8-rumus-luas-lingkaran_1265_711.jpg', caption='gambar lingkarn')
    r=st.number_input('Silahkan Masukan Jari-jari',min_value=0)

    if st.button('hitung'):
        luas = math.pi*r*r
        st.success(f'luas lingkaran adalah {luas:2f}')

