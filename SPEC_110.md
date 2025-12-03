`stage110/SPEC_110.md` を新規作成して、以下の内容にしてください：

```markdown
# SPEC_110 – QSP-108 File Transfer Specification

## 1. Overview
Stage110 defines a quantum-safe file-transfer protocol built on top of QSP-108.  
The goal is to provide authenticated, integrity-checked encrypted file delivery  
using a QKD-derived symmetric key.

---

## 2. Cryptographic Components

### 2.1 Base Key
- Length: 64–128 bytes
- Origin: QKD (demo key used in Stage110)

### 2.2 Key Derivation (HKDF)
session_key = HKDF(key = qkd_key, info="QSP-108", length=32)

yaml
コードをコピーする

### 2.3 AEAD Encryption (AES-256-GCM)
- Nonce: 12 bytes (random)
- Ciphertext: variable length
- Tag: 16 bytes (GCM authentication tag)

---

## 3. Associated Data (AAD)

The following metadata is authenticated but not encrypted:

| Field        | Description             |
|--------------|-------------------------|
| protocol     | "QSP-108-v1"            |
| role         | "client" or "server"    |
| purpose      | "stage110_file_transfer"|
| filename     | Sent file name          |
| timestamp    | Unix epoch (int)        |

---

## 4. JSON Ciphertext Format

```json
{
  "nonce": "BASE64...",
  "ciphertext": "BASE64...",
  "tag": "BASE64...",
  "associated_data": {
    "protocol": "QSP-108-v1",
    "role": "client",
    "purpose": "stage110_file_transfer",
    "filename": "sample_message.txt",
    "timestamp": 1234567890
  }
}
5. Transport Layer (TCP)
Client → Server
Read file (binary)

Encrypt with QSP-108

Serialize JSON

Send over TCP

Server
Receive full JSON

Parse into QSP108Ciphertext

Verify GCM tag

Decrypt

Save as:

php-template
コードをコピーする
received_<filename>
6. Security Notes
GCM provides authenticated encryption

Replay protection is handled by timestamp

Protocol is fully compatible with future real-world QKD hardware

Cryptographic layer is strictly separated from network layer

7. Future Extensions
Support for large files (streaming mode)

Multi-file sessions

Image / PDF encryption (Stage111)

Real QKD API integration

8. Version
SPEC_110 – v1.0
Author: Motohiro Suzuki (鈴木基弘)
2025