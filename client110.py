# client110.py
import socket
from pathlib import Path

from qsp_108_protocol import qsp108_encrypt

HOST = "127.0.0.1"
PORT = 5010

# サーバーと共有していると仮定する QKD 由来の鍵（デモ用）
DEMO_QKD_KEY = b"QSP-108-DEMO-KEY-" * 4  # server110.py と同じ


# 送信するファイルパス（自分の好きなファイルに書き換えてOK）
FILE_TO_SEND = "sample_message.txt"


def run_client():
    print("[CLIENT] Stage110 file client started.")
    file_path = Path(FILE_TO_SEND)

    if not file_path.exists():
        raise FileNotFoundError(f"{file_path} が見つかりません。先にこのファイルを作成してください。")

    # ファイル読み込み（バイナリ）
    data = file_path.read_bytes()
    print(f"[CLIENT] Read file: {file_path} ({len(data)} bytes)")

    # QSP-108 で暗号化
    cipher_obj = qsp108_encrypt(
        qkd_key=DEMO_QKD_KEY,
        plaintext=data,
        role="client",
        purpose="stage110_file_transfer",
        extra_context={
            "filename": file_path.name,
        },
    )

    json_data = cipher_obj.to_json().encode("utf-8")

    # サーバーへ送信
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        print(f"[CLIENT] Connecting to {HOST}:{PORT} ...")
        s.connect((HOST, PORT))
        s.sendall(json_data)
        print("[CLIENT] Encrypted file sent.")

        # サーバーからの応答
        response = s.recv(1024)
        print("[CLIENT] Server reply:", response.decode("utf-8"))


if __name__ == "__main__":
    run_client()
