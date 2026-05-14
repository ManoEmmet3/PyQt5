import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QComboBox, QCheckBox,
    QRadioButton, QPushButton, QGroupBox, QVBoxLayout,
    QHBoxLayout, QGridLayout, QTabWidget, QTextEdit,
    QTableWidget, QLineEdit, QSpinBox,
    QDateTimeEdit, QSlider, QDial,
    QProgressBar
)
from PyQt5.QtCore import Qt, QDateTime


class Janela(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Styles")
        self.resize(520, 420)

        layout_principal = QVBoxLayout()
        layout_principal.setSpacing(8)

        topo = QHBoxLayout()

        topo.addWidget(QLabel("Style:"))

        combo = QComboBox()
        combo.addItems(["Fusion"])
        combo.setFixedWidth(100)

        topo.addWidget(combo)

        topo.addWidget(QCheckBox("Use palette"))
        topo.addWidget(QCheckBox("Disable"))

        layout_principal.addLayout(topo)

        grid = QGridLayout()

        grupo1 = QGroupBox("Group 1")
        v1 = QVBoxLayout()

        rb1 = QRadioButton("Radio 1")
        rb2 = QRadioButton("Radio 2")
        rb3 = QRadioButton("Radio 3")

        rb1.setChecked(True)

        v1.addWidget(rb1)
        v1.addWidget(rb2)
        v1.addWidget(rb3)
        v1.addWidget(QCheckBox("Tri-state"))

        grupo1.setLayout(v1)

        grupo2 = QGroupBox("Group 2")
        v2 = QVBoxLayout()

        v2.addWidget(QPushButton("Default"))

        toggle = QPushButton("Toggle")
        toggle.setCheckable(True)

        v2.addWidget(toggle)

        flat = QPushButton("Flat")
        flat.setFlat(True)

        v2.addWidget(flat)

        grupo2.setLayout(v2)

        tabs = QTabWidget()

        tabela = QTableWidget(20, 10)

        tabela.setHorizontalHeaderLabels([
            "Coluna 1", "Coluna 2", "Coluna 3", "Coluna 4",
            "Coluna 5", "Coluna 6", "Coluna 7", "Coluna 8",
            "Coluna 9", "Coluna 10"
        ])

        tabela.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        tabela.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOn)

        tabs.addTab(tabela, "Table")

        texto = QTextEdit()
        tabs.addTab(texto, "Text Edit")

        grupo3 = QGroupBox("Group 3")
        v3 = QVBoxLayout()

        senha = QLineEdit()
        senha.setEchoMode(QLineEdit.Password)

        spin = QSpinBox()
        spin.setValue(50)

        data = QDateTimeEdit(QDateTime.currentDateTime())

        slider = QSlider(Qt.Horizontal)

        dial = QDial()
        dial.setFixedSize(60, 60)
        dial.setNotchesVisible(True)
        dial.setWrapping(False)

        linha_slider = QHBoxLayout()
        linha_slider.addWidget(slider)
        linha_slider.addWidget(dial)

        v3.addWidget(senha)
        v3.addWidget(spin)
        v3.addWidget(data)
        v3.addLayout(linha_slider)

        grupo3.setLayout(v3)

        grid.addWidget(grupo1, 0, 0)
        grid.addWidget(grupo2, 0, 1)
        grid.addWidget(tabs, 1, 0)
        grid.addWidget(grupo3, 1, 1)

        layout_principal.addLayout(grid)

        barra = QProgressBar()
        barra.setValue(22)

        barra.setStyleSheet("""
        QProgressBar {
            border: 1px solid gray;
            border-radius: 5px;
            text-align: center;
            height: 18px;
            background-color: #eeeeee;
        }

        QProgressBar::chunk {
            background-color: #3498db;
            border-radius: 5px;
        }
        """)

        layout_principal.addWidget(barra)

        self.setLayout(layout_principal)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    janela = Janela()
    janela.show()

    sys.exit(app.exec_())