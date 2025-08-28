import sys
from PyQt5.QtWidgets import (QApplication, QWidget,
                             QLineEdit, QPushButton,
                             QHBoxLayout, QVBoxLayout,
                             QLabel, QRadioButton,
                             QButtonGroup, QSizePolicy,)
from PyQt5.QtCore import Qt, QSize
import random, string

class PyShuffle(QWidget):
    def __init__(self):
        super().__init__()

        # Result display
        self.result = QLabel("The result will appear here", self)
        self.result.setTextInteractionFlags(Qt.TextSelectableByMouse)

        # Input fields
        self.seed_field = QLineEdit(self)
        self.seed_field.setPlaceholderText("Enter seed (integer)")

        self.text_field = QLineEdit(self)
        self.text_field.setPlaceholderText("Enter text (plain or encrypted)")

        # Radio buttons for mode
        self.encrypt_radio = QRadioButton("Encrypt", self)
        self.decrypt_radio = QRadioButton("Decrypt", self)
        self.encrypt_radio.setChecked(True)
        self.mode_group = QButtonGroup(self)
        self.mode_group.addButton(self.encrypt_radio)
        self.mode_group.addButton(self.decrypt_radio)

        # Single submit button
        self.submit_button = QPushButton("Submit", self)

        self.initUI()

        # Character sets
        self.chars = list(string.punctuation + string.digits + string.ascii_letters + " ")
        self.new_chars = self.chars.copy() # will become the twisted version of chars

    def initUI(self):
        self.setWindowTitle("PyShuffle")
        self.resize(500, 300)

        self.setStyleSheet("""
            QLabel {
                font-size: 16px;
            }
            QLineEdit {
                font-size: 16px;
                padding: 6px;
            }
            QRadioButton {
                font-size: 16px;
            }
            QPushButton {
                font-size: 16px;
                padding: 6px 12px;
            }
        """)

        # main layout
        main_layout = QVBoxLayout()
        main_layout.setAlignment(Qt.AlignCenter)  # center everything vertically + horizontally

        # Result
        self.result.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.result, alignment=Qt.AlignCenter)

        # Seed field
        main_layout.addWidget(self.seed_field, alignment=Qt.AlignCenter)
        self.seed_field.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.seed_field.setMinimumWidth(400)

        # Text field
        main_layout.addWidget(self.text_field, alignment=Qt.AlignCenter)
        self.text_field.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.text_field.setMinimumWidth(400)

        # Radio buttons row
        row_radio = QHBoxLayout()
        row_radio.setAlignment(Qt.AlignCenter)  # center the row itself
        row_radio.addWidget(self.encrypt_radio)
        row_radio.addWidget(self.decrypt_radio)
        main_layout.addLayout(row_radio)

        # Submit button
        main_layout.addWidget(self.submit_button, alignment=Qt.AlignCenter)
        self.submit_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.submit_button.setMinimumWidth(400)

        # set main layout
        self.setLayout(main_layout)

        # connect button
        self.submit_button.clicked.connect(self.process)

    # take seed, use to create twisted chars
    def get_seed(self):
        try:
            key = int(self.seed_field.text())
        except ValueError:
            self.result.setText("Invalid seed. Please enter an integer.")
            return False
        random.seed(key)
        self.new_chars = self.chars.copy() # reset to original
        random.shuffle(self.new_chars) # shuffle fresh copy
        return True

    # take palin text, return encrypted text
    def encryption(self):
        plain_text = self.text_field.text()
        try:
            cipher_text = "".join(self.new_chars[self.chars.index(letter)] for letter in plain_text)
        except ValueError:
            self.result.setText("Invalid character in input text.")
            return
        self.result.setText(cipher_text)

    # take encrypted text, return plain text
    def decryption(self):
        cipher_text = self.text_field.text()
        try:
            plain_text = "".join(self.chars[self.new_chars.index(letter)] for letter in cipher_text)
        except ValueError:
            self.result.setText("Invalid character in input text.")
            return
        self.result.setText(plain_text)

    def process(self):
        if not self.get_seed():
            return # stop if seed invalid
        if self.encrypt_radio.isChecked():
            self.encryption()
        else:
            self.decryption()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pyshuffle = PyShuffle()
    pyshuffle.show()
    sys.exit(app.exec_())