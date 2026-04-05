# -*- coding: utf-8 -*-
"""LATIHAN STKI MUHAMMAD BINTANG

Program untuk demonstrasi Text Preprocessing dalam Sistem Temu Kembali Informasi
- Case Folding
- Filtering
- Stopword Removal
- Stemming
"""

import pandas as pd
import os
from tkinter import Tk, ttk, scrolledtext
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
import re

# Data dokumen
d1 = "Kampus Unitama berlokasi di Jalan Perintis Kemerdekaan No.75 Makassar"
d2 = "Dosen-dosen Unitama sedang liburan bersama mahasiswa"
d3 = "Dosen-dosen se-kota Makassar mengikuti pelatihan #peningkatan kompetensi dosen#"
q = "Kampus Unitama Makassar"

def case_folding(text):
    """Mengubah teks menjadi lowercase"""
    return text.lower()

def filtering_teks(text):
    """Menghapus karakter non-huruf dari teks"""
    # Mengganti tanda baca, angka, dan karakter spesial dengan spasi
    clean_text = re.sub(r'[^a-zA-Z]', ' ', text)
    # Menghapus spasi ganda untuk hasil yang lebih rapi
    clean_text = re.sub(r'\s+', ' ', clean_text).strip()
    return clean_text

def stopword_removal(text):
    """Menghapus stopwords (kata yang umum dan tidak bermakna)"""
    factory = StopWordRemoverFactory()
    stopword = factory.create_stop_word_remover()
    return stopword.remove(text)

def stemming_teks(text):
    """Mengubah kata ke bentuk dasarnya (stemming)"""
    factory = StemmerFactory()
    stemmer = factory.create_stemmer()
    return stemmer.stem(text)

def process_documents():
    """Memproses dokumen melalui semua tahapan preprocessing"""
    # Membuat dictionary data
    data = {
        'id_dokumen': ['d1', 'd2', 'd3', 'q'],
        'isi_dokumen': [d1, d2, d3, q]
    }

    # Membuat dataframe
    df = pd.DataFrame(data)

    # Menampilkan hasil di console
    print("\n" + "="*80)
    print("DATA DOKUMEN AWAL")
    print("="*80)
    print(df.to_string(index=False))

    # Case Folding
    df['case_folding'] = df['isi_dokumen'].apply(case_folding)

    print("\n" + "="*80)
    print("SETELAH CASE FOLDING (Konversi ke lowercase)")
    print("="*80)
    print(df[['id_dokumen', 'case_folding']].to_string(index=False))

    # Filtering
    df['filtering'] = df['case_folding'].apply(filtering_teks)

    print("\n" + "="*80)
    print("SETELAH FILTERING (Hapus karakter non-huruf)")
    print("="*80)
    print(df[['id_dokumen', 'filtering']].to_string(index=False))

    # Stopword Removal
    df['stopword_removal'] = df['filtering'].apply(stopword_removal)

    print("\n" + "="*80)
    print("SETELAH STOPWORD REMOVAL (Hapus kata umum)")
    print("="*80)
    print(df[['id_dokumen', 'stopword_removal']].to_string(index=False))

    # Stemming
    df['stemming'] = df['stopword_removal'].apply(stemming_teks)

    print("\n" + "="*80)
    print("SETELAH STEMMING (Ubah ke bentuk dasar)")
    print("="*80)
    print(df[['id_dokumen', 'stemming']].to_string(index=False))

    print("\n" + "="*80)
    print("RINGKASAN SEMUA TAHAPAN")
    print("="*80)
    print(df.to_string(index=False))

    return df

def create_gui_window(df):
    """Membuat jendela GUI untuk menampilkan hasil preprocessing"""
    root = Tk()
    root.title("LATIHAN STKI - Text Preprocessing")
    root.geometry("1200x700")

    # Membuat Notebook (Tab)
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    # Tab 1: Data Awal
    frame1 = ttk.Frame(notebook)
    notebook.add(frame1, text="1. Data Awal")
    text1 = scrolledtext.ScrolledText(frame1, wrap=True, font=("Arial", 10))
    text1.pack(fill="both", expand=True, padx=10, pady=10)
    text1.insert("1.0", df[['id_dokumen', 'isi_dokumen']].to_string())
    text1.config(state="disabled")

    # Tab 2: Case Folding
    frame2 = ttk.Frame(notebook)
    notebook.add(frame2, text="2. Case Folding")
    text2 = scrolledtext.ScrolledText(frame2, wrap=True, font=("Arial", 10))
    text2.pack(fill="both", expand=True, padx=10, pady=10)
    text2.insert("1.0", df[['id_dokumen', 'isi_dokumen', 'case_folding']].to_string())
    text2.config(state="disabled")

    # Tab 3: Filtering
    frame3 = ttk.Frame(notebook)
    notebook.add(frame3, text="3. Filtering")
    text3 = scrolledtext.ScrolledText(frame3, wrap=True, font=("Arial", 10))
    text3.pack(fill="both", expand=True, padx=10, pady=10)
    text3.insert("1.0", df[['id_dokumen', 'filtering']].to_string())
    text3.config(state="disabled")

    # Tab 4: Stopword Removal
    frame4 = ttk.Frame(notebook)
    notebook.add(frame4, text="4. Stopword Removal")
    text4 = scrolledtext.ScrolledText(frame4, wrap=True, font=("Arial", 10))
    text4.pack(fill="both", expand=True, padx=10, pady=10)
    text4.insert("1.0", df[['id_dokumen', 'stopword_removal']].to_string())
    text4.config(state="disabled")

    # Tab 5: Stemming
    frame5 = ttk.Frame(notebook)
    notebook.add(frame5, text="5. Stemming")
    text5 = scrolledtext.ScrolledText(frame5, wrap=True, font=("Arial", 10))
    text5.pack(fill="both", expand=True, padx=10, pady=10)
    text5.insert("1.0", df[['id_dokumen', 'stemming']].to_string())
    text5.config(state="disabled")

    # Tab 6: Ringkasan Lengkap
    frame6 = ttk.Frame(notebook)
    notebook.add(frame6, text="6. Ringkasan Lengkap")
    text6 = scrolledtext.ScrolledText(frame6, wrap=True, font=("Courier", 9))
    text6.pack(fill="both", expand=True, padx=10, pady=10)
    text6.insert("1.0", df.to_string())
    text6.config(state="disabled")

    root.mainloop()

if __name__ == "__main__":
    print("╔" + "="*78 + "╗")
    print("║" + " "*20 + "LATIHAN STKI - TEXT PREPROCESSING" + " "*24 + "║")
    print("║" + " "*15 + "Muhammad Bintang - Sistem Temu Kembali Informasi" + " "*13 + "║")
    print("╚" + "="*78 + "╝")

    # Proses dokumen
    df = process_documents()

    # Tampilkan GUI
    print("\n➤ Membuka jendela tampilan desktop...")
    create_gui_window(df)