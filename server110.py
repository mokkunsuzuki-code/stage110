# server110.py
import socket
from pathlib import Path

from qsp_108_protocol import qsp108_decrypt, QSP108Ciphertext

HOST = "127.0.0.1"
PORT = 5010

# クライアントと共有していると仮定する QKD 由来の鍵（デモ用）
DEMO_QKD_KEY = b"QSP-108-DEMO-KEY-" * 4  # 68 bytes


def run_server():
    print("[SERVER] Stage110 file server started.")
    print(f"[SERVER] Listening on {HOST}:{PORT} ...")

    qkd_key = DEMO_QKD_KEY

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Client connected from {addr}")

            # 受信（最大50MB想定）
            data = conn.recv(50 * 1024 * 1024).decode("utf-8")
            print(f"[SERVER] Received JSON length: {len(data)} bytes")

            # JSON → QSP108Ciphertext
            cipher_obj = QSP108Ciphertext.from_json(data)

            # 復号
            plaintext = qsp108_decrypt(qkd_key, cipher_obj)

            # associated_data からファイル名を取り出す
            ad = cipher_obj.associated_data
            filename = ad.get("filename", "received_file.bin")

            # 保存先ファイル名を決定
            out_name = f"received_{Path(filename).name}"
            out_path = Path(out_name)

            with open(out_path, "wb") as f:
                f.write(plaintext)

            print(f"[SERVER] Decrypted file saved as: {out_path}")

            conn.sendall(b"OK")


if __name__ == "__main__":
    run_server()

