import streamlit as st
from modules.password_checker import check_password
from modules.file_integrity import calculate_hash
from modules.encryption import encrypt_file, decrypt_file
from modules.url_scanner import analyse_url
st.set_page_config(
    page_title="SecuraX",
    page_icon="🛡️",
    layout="wide"
)

st.markdown(
    "<h1 style='text-align: center;'>🛡️ SecuraX</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3 style='text-align: center;'>Integrated Cybersecurity Platform</h3>",
    unsafe_allow_html=True
)

option = st.sidebar.selectbox(
    "Choose Module",
    (
        "Password Security Analyzer",
        "File Integrity Checker",
        "AES File Encryption",
        "URL Security Scanner"
    )
)

if option == "Password Security Analyzer":

    st.header("🔐 Password Security Analyzer")

    password = st.text_input(
        "Enter Password",
        type="password"
    )

    if st.button("Check Password"):

        result = check_password(password)

        st.subheader(result["strength"])

        st.write(f"Security Score: {result['score']}/5")

        if result["feedback"]:
            st.write("### Suggestions")

            for item in result["feedback"]:
                st.write(f"• {item}")

elif option == "File Integrity Checker":
    st.header("📂 File Integrity Checker")

    uploaded_file = st.file_uploader(
        "Choose a file",
        type=None
    )

    if uploaded_file is not None:

        with open(uploaded_file.name, "wb") as f:
            f.write(uploaded_file.getbuffer())

        file_hash = calculate_hash(uploaded_file.name)

        st.success("Hash Generated Successfully!")

        st.write("### SHA-256 Hash")

        st.code(file_hash)
        original_hash = st.text_input(
            "Enter Original SHA-256 Hash"
        )

        if st.button("Verify Integrity"):

            if file_hash == original_hash:
                st.success("✅ File Integrity Verified")

            else:
                st.error("❌ File Has Been Modified")

elif option == "AES File Encryption":

    st.header("🔒 AES File Encryption")

    operation = st.radio(
        "Choose Operation",
        ("Encrypt File", "Decrypt File")
    )

    uploaded_file = st.file_uploader("Choose File")

    if uploaded_file is not None:

        with open(uploaded_file.name, "wb") as f:
            f.write(uploaded_file.getbuffer())

        if operation == "Encrypt File":

            if st.button("Encrypt"):

                result = encrypt_file(uploaded_file.name)

                if result["status"] == "success":
                    st.success(result["message"])
                else:
                    st.error(result["message"])

        else:

            if st.button("Decrypt"):

                result = decrypt_file(uploaded_file.name)

                if result["status"] == "success":
                    st.success(result["message"])
                else:
                    st.error(result["message"])

elif option == "URL Security Scanner":

    st.header("🌐 URL Security Scanner")

    url = st.text_input("Enter URL")

    if st.button("Scan URL"):

        result = analyse_url(url)

        st.write(f"**Risk Score:** {result['risk_score']}")
        st.write(f"**Verdict:** {result['verdict']}")

        if result["findings"]:
            st.write("### Findings")
            for item in result["findings"]:
                st.write(f"• {item}")
        else:
            st.success("✅ No suspicious indicators detected.")