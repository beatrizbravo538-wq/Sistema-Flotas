# informes_tab.py

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QTextEdit, QFileDialog
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

class InformesTab(QWidget):
    def __init__(self, cursor, parent=None):
        super().__init__(parent)
        self.cursor = cursor
        self.init_ui()

    def init_ui(self):
        # Set up main layout
        main_layout = QVBoxLayout(self)

        # Create a placeholder label
        self.info_label = QLabel("Generar informes a partir de los datos.")
        main_layout.addWidget(self.info_label)

        # Create button to generate plots
        button_layout = QHBoxLayout()
        self.plot_button = QPushButton("Generar Informe")
        self.plot_button.clicked.connect(self.generate_report)
        button_layout.addWidget(self.plot_button)

        # Create button to export PDF
        self.pdf_button = QPushButton("Exportar PDF")
        self.pdf_button.clicked.connect(self.export_to_pdf)
        button_layout.addWidget(self.pdf_button)

        main_layout.addLayout(button_layout)

        # Create layout for bar plots
        bar_plots_layout = QVBoxLayout()
        main_layout.addLayout(bar_plots_layout)

        # Set up the plot area for distance, time, and combustible
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        bar_plots_layout.addWidget(self.canvas)

        # Create a layout for the pie chart and text
        pie_and_text_layout = QVBoxLayout()
        main_layout.addLayout(pie_and_text_layout)

        # Set up the pie chart area
        self.pie_figure = Figure()
        self.pie_canvas = FigureCanvas(self.pie_figure)
        pie_and_text_layout.addWidget(self.pie_canvas)

        # Create a text area for additional information
        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True)
        pie_and_text_layout.addWidget(self.info_text)

    def generate_report(self):
        # Fetch data for total distance and time by vehicle
        report_data = self.get_distance_and_time_by_vehicle()
        # Fetch data for most visited distritos
        distrito_data = self.get_most_visited_distritos()
        # Fetch data for current month statistics
        current_month_data = self.get_current_month_statistics()

        # Clear any existing plots
        self.figure.clear()
        self.pie_figure.clear()

        # Plot distance and time
        ax1 = self.figure.add_subplot(121)
        self.plot_distance_time(ax1, report_data)

        # Plot combustible cost
        ax2 = self.figure.add_subplot(122)
        self.plot_combustible(ax2, report_data)

        # Plot most visited distritos
        self.plot_distritos_pie(distrito_data)

        # Update text info
        self.update_text_info(current_month_data)

        # Draw the canvases
        self.canvas.draw()
        self.pie_canvas.draw()

    def plot_distance_time(self, ax, report_data):
        vehicles = [data['placa'] for data in report_data]
        total_distances = [data['total_distance'] for data in report_data]
        total_times = [data['total_time'] for data in report_data]

        bar_width = 0.35
        indices = np.arange(len(vehicles))

        ax.bar(indices, total_distances, bar_width, label='Distancia total (km)', color='blue')
        ax.bar(indices + bar_width, total_times, bar_width, label='Tiempo total (h)', color='green')

        ax.set_title('Distancia y tiempo total por vehículo')
        ax.set_ylabel('Valor')
        ax.set_xlabel('Vehículo')
        ax.set_xticks(indices + bar_width / 2)
        ax.set_xticklabels(vehicles, ha='right', fontsize=5)
        ax.legend()

    def plot_combustible(self, ax, report_data):
        vehicles = [data['placa'] for data in report_data]
        total_distances = [data['total_distance'] for data in report_data]
        total_fuel_costs = [distance * 20 / 100 for distance in total_distances]

        ax.bar(vehicles, total_fuel_costs, color='orange')
        ax.set_title('Costo total de combustible por vehículo')
        ax.set_ylabel('Costo en soles (S/.)')
        ax.set_xlabel('Vehículo')
        ax.set_xticklabels(vehicles, ha='right', fontsize=5)

    def plot_distritos_pie(self, distrito_data):
        distritos = [data['distrito_destino'] for data in distrito_data]
        counts = [data['count'] for data in distrito_data]

        ax = self.pie_figure.add_subplot(111)
        ax.pie(counts, labels=distritos, autopct='%1.1f%%', startangle=90)
        ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle

    def update_text_info(self, current_month_data):
        total_fuel_cost = current_month_data['total_fuel_cost']
        total_km = current_month_data['total_km']
        total_time = current_month_data['total_time']

        text = (f"Costo total de combustible por mes: (S/.) {total_fuel_cost:.2f}\n"
                f"Recorrido total por mes: {total_km:.2f} km\n"
                f"Tiempo total recorrido por mes: {total_time:.2f} h\n")
        self.info_text.setText(text)

    def export_to_pdf(self):
        file_dialog = QFileDialog(self, "Guardar PDF", "", "PDF Files (*.pdf)")
        if file_dialog.exec():
            pdf_file_path = file_dialog.selectedFiles()[0]
            if not pdf_file_path.lower().endswith('.pdf'):
                pdf_file_path += '.pdf'

            # Create a PDF file
            with PdfPages(pdf_file_path) as pdf:
                # Save the bar plots
                self.figure.savefig(pdf, format='pdf')
                self.pie_figure.savefig(pdf, format='pdf')

                # Add the text information to the PDF
                c = canvas.Canvas(pdf_file_path, pagesize=letter)
                text = self.info_text.toPlainText()
                c.drawString(50, 750, text)
                c.save()

                print(f"PDF exported to {pdf_file_path}")

    def get_distance_and_time_by_vehicle(self):
        query = """
        SELECT v.placa, 
               SUM(a.distancia) AS total_distance, 
               SUM(a.tiempo_estimado) AS total_time
        FROM Vehiculos v
        JOIN Asignaciones a ON v.id_vehiculo = a.id_vehiculo
        JOIN Rutas r ON a.id_ruta = r.id_ruta
        GROUP BY v.placa
        """
        self.cursor.execute(query)
        rows = self.cursor.fetchall()

        report_data = [{'placa': row[0], 'total_distance': row[1], 'total_time': row[2]} for row in rows]

        return report_data

    def get_most_visited_distritos(self):
        query = """
        SELECT r.distrito_destino, COUNT(*) AS count
        FROM Asignaciones a
        JOIN Rutas r ON a.id_ruta = r.id_ruta
        GROUP BY r.distrito_destino
        ORDER BY count DESC
        """
        self.cursor.execute(query)
        rows = self.cursor.fetchall()

        distrito_data = [{'distrito_destino': row[0], 'count': row[1]} for row in rows]

        return distrito_data

    def get_current_month_statistics(self):
        current_month = datetime.now().strftime('%Y-%m')
        # 20 soles por cada 100 km
        query = """
        SELECT 
            SUM(distancia) AS total_km,
            SUM(tiempo_estimado) AS total_time,
            SUM(distancia) * 20 / 100 AS total_fuel_cost
        FROM Asignaciones
        WHERE FORMAT(fecha_asignacion, 'yyyy-MM') = ?
        """
        self.cursor.execute(query, (current_month,))
        row = self.cursor.fetchone()

        return {
            'total_km': row[0] if row[0] else 0,
            'total_time': row[1] if row[1] else 0,
            'total_fuel_cost': row[2] if row[2] else 0
        }
