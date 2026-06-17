import sys
import requests
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.ecc import Ui_MainWindow


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btn_gen_keys.clicked.connect(self.call_api_gen_keys)
        self.ui.btn_sign.clicked.connect(self.call_api_sign)
        self.ui.btn_verify.clicked.connect(self.call_api_verify)

    def call_api_gen_keys(self):
        url = "http://127.0.0.1:5000/api/ecc/generate_keys"

        try:
            response = requests.get(url)

            if response.status_code == 200:
                data = response.json()

                QMessageBox.information(
                    self,
                    "ECC",
                    data.get("message", "Generate Keys Successfully")
                )
            else:
                QMessageBox.warning(
                    self,
                    "ECC",
                    f"API Error: {response.status_code}"
                )

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(
                self,
                "Connection Error",
                str(e)
            )

    def call_api_sign(self):
        url = "http://127.0.0.1:5000/api/ecc/sign"

        payload = {
            "message": self.ui.txt_info.toPlainText()
        }

        try:
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                data = response.json()

                signature = data.get("signature", "")

                # QPlainTextEdit phải dùng setPlainText
                self.ui.txt_sign.setPlainText(signature)

                QMessageBox.information(
                    self,
                    "ECC",
                    "Signed Successfully"
                )
            else:
                QMessageBox.warning(
                    self,
                    "ECC",
                    f"API Error: {response.status_code}"
                )

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(
                self,
                "Connection Error",
                str(e)
            )

    def call_api_verify(self):
        url = "http://127.0.0.1:5000/api/ecc/verify"

        payload = {
            "message": self.ui.txt_info.toPlainText(),
            "signature": self.ui.txt_sign.toPlainText()
        }

        try:
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                data = response.json()

                if data.get("is_verified", False):
                    QMessageBox.information(
                        self,
                        "ECC",
                        "Verified Successfully"
                    )
                else:
                    QMessageBox.warning(
                        self,
                        "ECC",
                        "Verification Failed"
                    )
            else:
                QMessageBox.warning(
                    self,
                    "ECC",
                    f"API Error: {response.status_code}"
                )

        except requests.exceptions.RequestException as e:
            QMessageBox.critical(
                self,
                "Connection Error",
                str(e)
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MyApp()
    window.show()

    sys.exit(app.exec_())