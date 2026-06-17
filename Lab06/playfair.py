import sys
import requests

from PyQt5.QtWidgets import QApplication, QMainWindow
from playfaircipher_ui import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Thiết lập UI
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Kết nối sự kiện cho các nút
        self.ui.btnEncrypt.clicked.connect(self.encrypt)
        self.ui.btnDecrypt.clicked.connect(self.decrypt)
    
    def encrypt(self):
        """Mã hóa văn bản"""
        try:
            key = self.ui.txtKey.toPlainText().strip()
            plaintext = self.ui.txtPlain.toPlainText().strip()
            
            if not key or not plaintext:
                self.ui.txtCipher.setPlainText("⚠️ Vui lòng nhập đầy đủ Key và Plain Text!")
                return
            
            # Gọi API mã hóa
            response = requests.post(
                "http://127.0.0.1:5000/api/playfair/encrypt",
                json={
                    "key": key,
                    "message": plaintext
                },
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                self.ui.txtCipher.setPlainText(result["encrypted_message"])
            else:
                self.ui.txtCipher.setPlainText(f"❌ Lỗi: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            self.ui.txtCipher.setPlainText("❌ Không thể kết nối đến server Flask!\nVui lòng chạy app.py trước.")
        except Exception as e:
            self.ui.txtCipher.setPlainText(f"❌ Lỗi: {str(e)}")
    
    def decrypt(self):
        """Giải mã văn bản"""
        try:
            key = self.ui.txtKey.toPlainText().strip()
            ciphertext = self.ui.txtCipher.toPlainText().strip()
            
            if not key or not ciphertext:
                self.ui.txtPlain.setPlainText("⚠️ Vui lòng nhập đầy đủ Key và Cipher Text!")
                return
            
            # Gọi API giải mã
            response = requests.post(
                "http://127.0.0.1:5000/api/playfair/decrypt",
                json={
                    "key": key,
                    "message": ciphertext
                },
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                self.ui.txtPlain.setPlainText(result["decrypted_message"])
            else:
                self.ui.txtPlain.setPlainText(f"❌ Lỗi: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            self.ui.txtPlain.setPlainText("❌ Không thể kết nối đến server Flask!\nVui lòng chạy app.py trước.")
        except Exception as e:
            self.ui.txtPlain.setPlainText(f"❌ Lỗi: {str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())