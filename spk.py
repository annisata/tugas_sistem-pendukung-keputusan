import streamlit as st

# Judul Aplikasi
st.title("Aplikasi Multi-Fitur dengan Streamlit")

# Menu Navigasi
menu = st.sidebar.radio("Pilih Fitur:", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

# ---------------- Fitur 1: Kalkulator ----------------
if menu == "Kalkulator":
    st.header("Kalkulator Sederhana")

    a = st.number_input("Masukkan angka pertama", value=0.0)
    b = st.number_input("Masukkan angka kedua", value=0.0)
    operator = st.selectbox("Pilih operator", ["+", "-", "×", "÷"])

    if st.button("Hitung"):
        if operator == "+":
            hasil = a + b
        elif operator == "-":
            hasil = a - b
        elif operator == "×":
            hasil = a * b
        elif operator == "÷":
            hasil = "Tidak bisa dibagi nol" if b == 0 else a / b
        st.success(f"Hasil: {hasil}")

# ---------------- Fitur 2: Konversi Suhu ----------------
elif menu == "Konversi Suhu":
    st.header("Konversi Suhu")

    input_value = st.number_input("Masukkan nilai suhu", value=0.0)
    input_unit = st.selectbox("Dari satuan", ["Celcius", "Reamur", "Fahrenheit"])
    output_unit = st.selectbox("Ke satuan", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi"):
        if input_unit == "Celcius":
            if output_unit == "Celcius":
                result = input_value
            elif output_unit == "Reamur":
                result = (4/5) * input_value
            elif output_unit == "Fahrenheit":
                result = (9/5) * input_value + 32

        elif input_unit == "Reamur":
            if output_unit == "Celcius":
                result = (5/4) * input_value
            elif output_unit == "Reamur":
                result = input_value
            elif output_unit == "Fahrenheit":
                result = (9/4) * input_value + 32

        elif input_unit == "Fahrenheit":
            if output_unit == "Celcius":
                result = (5/9) * (input_value - 32)
            elif output_unit == "Reamur":
                result = (4/9) * (input_value - 32)
            elif output_unit == "Fahrenheit":
                result = input_value

        st.success(f"Hasil konversi: {result} {output_unit}")

# ---------------- Fitur 3: Deret Fibonacci ----------------
elif menu == "Deret Fibonacci":
    st.header("Deret Fibonacci")

    n = st.number_input("Masukkan jumlah bilangan Fibonacci", min_value=1, step=1)

    def fibonacci(n):
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[i-1] + fib[i-2])
        return fib[:n]

    if st.button("Generate"):
        hasil = fibonacci(int(n))
        st.success(f"Deret Fibonacci: {hasil}")
