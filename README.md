# Stage110 – Quantum-Safe File Transfer (QSP-108 + AES-256-GCM)

Stage110 integrates the QSP-108 quantum-safe encryption protocol  
(HKDF-SHA256 + AES-256-GCM + AAD) with real file transfer over TCP.

This stage demonstrates **secure file encryption + network transfer**  
using a QKD-derived shared key (demo key for now).

---

## 🔐 Features

- QSP-108 encryption (HKDF + AES-256-GCM)
- AAD-protected metadata (filename, role, protocol info)
- Secure file transfer over TCP
- Full integrity verification via GCM tag
- Safe binary reconstruction on the server side
- Designed for future integration with real QKD keys

---

## 📁 Folder Structure

stage110/
├── qsp_108_protocol.py # Stage108 cryptographic protocol
├── client110.py # Encrypts & sends files
├── server110.py # Receives & decrypts files
├── run_demo110.py # Demo usage guide
├── README.md
└── SPEC_110.md # (This document) technical specification

yaml
コードをコピーする

---

## ▶ How to Run

### 1. Prepare the file you want to send  
Create a file in the stage110 folder:

sample_message.txt

yaml
コードをコピーする

Write anything you like inside it.

---

### 2. Start the server (Terminal #1)

```bash
cd stage110
python3 server110.py
3. Start the client (Terminal #2)
bash
コードをコピーする
cd stage110
python3 client110.py
4. Check the result
The server folder will contain:

コードをコピーする
received_sample_message.txt
This is the decrypted, integrity-verified file.

🧠 Technical Summary
AES-256-GCM (AEAD)

HKDF-SHA256 key expansion

QKD-compatible key slot

JSON serialization of ciphertext

Metadata protection via AAD

TCP transport layer separated from cryptographic layer

This is equivalent to building a mini encrypted file-transfer system
with a quantum-safe cryptographic core.

ライセンス（License – MIT）
MIT License
Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction…

(以下 MIT ライセンス全文)