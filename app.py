import streamlit as st
import os
from indexing.indexer import ImageIndexer
from search.search_engine import SearchEngine

# Sabitler
IMAGE_FOLDER = "data/images"
INDEX_PATH = "data/image_index.json"

# Sayfa Ayarları
st.set_page_config(page_title="AI Image Search", layout="wide")

st.title("🤖 AI-Powered Image Search Decryption")
st.write("Write the object you want to search for (e.g., person, truck, car) below.")

# 1. İndeksleme Kontrolü (Daha önce yapılmadıysa yapar)
if not os.path.exists(INDEX_PATH):
    with st.spinner("The images are analyzed and indexed.The images ait."):
        indexer = ImageIndexer(IMAGE_FOLDER, INDEX_PATH)
        indexer.build_index()
    st.success("Indexing is completed!")

# 2. Arama Motorunu Başlat
search_engine = SearchEngine(INDEX_PATH)

# 3. Arama Kutusu
query = st.text_input("Search:", placeholder="Write something...")

if query:
    results = search_engine.search(query)
    
    if results:
        st.write(f"**{len(results)}** pieces of results were found:")
        
        # Sonuçları 4 kolonlu ızgara şeklinde göster
        cols = st.columns(4)
        for idx, image_name in enumerate(results):
            image_path = os.path.join(IMAGE_FOLDER, image_name)
            
            # Her resim için bir kolon seç
            col = cols[idx % 4]
            with col:
                st.image(image_path, caption=image_name, use_container_width=True)
    else:
        st.warning("No matching image was found.")

# Yan Menü (Bilgilendirme)
with st.sidebar:
    st.header("How to work?")
    st.write("Sample Queries:")
    st.code("person\nctruck\ndog")