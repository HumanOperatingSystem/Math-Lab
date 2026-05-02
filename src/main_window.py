import sys
import uuid
import json
import random
from PyQt6.QtWidgets import (QApplication, QMainWindow, QHBoxLayout, QVBoxLayout, QWidget, 
                             QTableWidget, QTableWidgetItem, QTabWidget, QCheckBox, QPushButton, QMessageBox, QDoubleSpinBox, QLabel)
from PyQt6.QtGui import QColor
from PyQt6.QtCore import QTimer, Qt
import pyqtgraph.opengl as gl
import numpy as np
from typing import List, Optional

from .simulation import SimulationEngine
from .organism import Organism
from .node_factory import NodeFactory

class MathLifeWindow(QMainWindow):
    def __init__(self, simulation: SimulationEngine):
        super().__init__()
        self.simulation = simulation
        self.simulation.spawn_initial_population()
        self.t = 0.0
        
        self.setWindowTitle("Math Life Mission Control")
        self.resize(1400, 800)
        
        main_widget = QWidget()
        layout = QHBoxLayout(main_widget)
        self.setCentralWidget(main_widget)
        
        # 1. Master Canvas (Shared)
        self.canvas = gl.GLViewWidget()
        layout.addWidget(self.canvas, stretch=2)
        
        # 2. Right-side Tabs
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs, stretch=1)
        
        self.setup_crucible()
        self.setup_pantheon()
        
        self.tabs.addTab(self.crucible_tab, "The Crucible (Live)")
        self.tabs.addTab(self.pantheon_tab, "The Pantheon Archive")
        
        # Rendering Items
        self.scatters = [gl.GLScatterPlotItem(size=0.1, pxMode=False) for _ in range(27)]
        self.pantheon_items = []
        for s in self.scatters: self.canvas.addItem(s)
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def setup_crucible(self):
        self.crucible_tab = QWidget()
        layout = QVBoxLayout(self.crucible_tab)
        self.table = QTableWidget(27, 6)
        self.table.setHorizontalHeaderLabels(["Grid", "Name", "Age", "Fitness", "Formula", "DNA Hash"])
        layout.addWidget(self.table)
        
        controls = QHBoxLayout()
        self.headless_checkbox = QCheckBox("Headless Mode")
        self.headless_checkbox.setChecked(True)
        controls.addWidget(self.headless_checkbox)
        
        controls.addWidget(QLabel("Min Fitness:"))
        self.fitness_spin = QDoubleSpinBox()
        self.fitness_spin.setRange(0, 5000)
        self.fitness_spin.setValue(600.0) # Default 600
        controls.addWidget(self.fitness_spin)
        layout.addLayout(controls)

    def setup_pantheon(self):
        self.pantheon_tab = QWidget()
        layout = QVBoxLayout(self.pantheon_tab)
        
        controls = QHBoxLayout()
        self.select_all_chk = QCheckBox("Select All/None")
        self.select_all_chk.stateChanged.connect(self.toggle_select_all)
        btn_del = QPushButton("Delete Selected")
        btn_del.clicked.connect(self.delete_selected)
        btn_copy = QPushButton("Copy Top 100")
        btn_copy.clicked.connect(self.copy_top_100)
        controls.addWidget(self.select_all_chk)
        controls.addWidget(btn_del)
        controls.addWidget(btn_copy)
        layout.addLayout(controls)
        
        self.archive_table = QTableWidget()
        self.archive_table.setColumnCount(4)
        self.archive_table.setHorizontalHeaderLabels(["Select", "Name", "Fitness", "Formula"])
        layout.addWidget(self.archive_table, stretch=1)
        
        self.refresh_archive()

    def refresh_archive(self):
        champions = self.simulation.registry.persistence.get_all_champions()
        self.archive_table.setRowCount(len(champions))
        for i, row in enumerate(champions):
            chk = QTableWidgetItem()
            chk.setCheckState(Qt.CheckState.Unchecked)
            self.archive_table.setItem(i, 0, chk)
            self.archive_table.setItem(i, 1, QTableWidgetItem(row['name']))
            self.archive_table.setItem(i, 2, QTableWidgetItem(f"{row['fitness']:.2f}"))
            self.archive_table.setItem(i, 3, QTableWidgetItem(row['formula']))
            
        self.archive_table.itemChanged.connect(self.update_frame)

    def toggle_select_all(self, state):
        self.archive_table.blockSignals(True)
        for i in range(self.archive_table.rowCount()):
            self.archive_table.item(i, 0).setCheckState(Qt.CheckState(state))
        self.archive_table.blockSignals(False)
        self.update_frame()

    def delete_selected(self):
        checked_rows = [i for i in range(self.archive_table.rowCount()) 
                        if self.archive_table.item(i, 0).checkState() == Qt.CheckState.Checked]
        if not checked_rows: return
        
        reply = QMessageBox.question(self, 'Confirm', f"Delete {len(checked_rows)} specimens?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            champions = self.simulation.registry.persistence.get_all_champions()
            for r in checked_rows:
                self.simulation.registry.persistence.delete_champion(champions[r]['id'])
            self.refresh_archive()

    def copy_top_100(self):
        champions = self.simulation.registry.persistence.get_all_champions()[:100]
        data = "Name\tFitness\tFormula\n"
        for c in champions:
            data += f"{c['name']}\t{c['fitness']:.2f}\t{c['formula']}\n"
        QApplication.clipboard().setText(data)
        QMessageBox.information(self, "Copied", "Top 100 champions copied to clipboard.")

    def update_frame(self):
        self.t += 0.05
        current_tab = self.tabs.currentIndex()
        
        # Reset master canvas
        for s in self.scatters: s.setData(pos=None)
        for item in self.pantheon_items: 
            self.canvas.removeItem(item)
        self.pantheon_items = []
        
        min_fitness = self.fitness_spin.value()
        
        if current_tab == 0: # Crucible (Live)
            # Find the best alive organism
            population = [o for o in self.simulation.population if o.fitness >= 0]
            if population:
                best_org = max(population, key=lambda o: o.fitness)
            
            for i in range(27):
                org = self.simulation.population[i]
                org.age += 1
                
                # Check Death/Promotion first
                pts, _ = org.get_points(self.t, 0, 0, 0)
                if len(pts) == 0 or org.fitness < min_fitness or org.age == 400:
                    if org.age == 400: self.simulation.registry.persistence.save_to_db(org)
                    self.simulation.population[i] = self._spawn_new_organism()
                    continue
                
                # Render only the best one
                if not self.headless_checkbox.isChecked() and org == best_org:
                    pts, cols = org.get_points(self.t, 0, 0, 0)
                    self.scatters[0].setData(pos=pts, color=cols)
            
            self._update_crucible_leaderboard()
        
        elif current_tab == 1: # Pantheon
            champions = self.simulation.registry.persistence.get_all_champions()
            selected = [champions[i] for i in range(self.archive_table.rowCount()) 
                        if self.archive_table.item(i, 0).checkState() == Qt.CheckState.Checked]
            
            top_10 = sorted(selected, key=lambda x: x['fitness'], reverse=True)[:10]
            for idx, row in enumerate(top_10):
                org = self._reconstruct(row)
                pts, cols = org.get_points(self.t, (idx % 3) * 12.0 - 12.0, (idx // 3) * 12.0 - 12.0, 0)
                if len(pts) == 0:
                    print(f"[DEBUG] Pantheon specimen {row['name']} returned empty geometry.")
                else:
                    scatter = gl.GLScatterPlotItem(pos=pts, color=cols, size=0.1, pxMode=False)
                    self.canvas.addItem(scatter)
                    self.pantheon_items.append(scatter)

    def _update_crucible_leaderboard(self):
        sorted_pop = sorted(self.simulation.population, key=lambda o: o.age, reverse=True)
        for i in range(27):
            org = sorted_pop[i]
            data = ["Grid 1", org.generate_name(), str(org.age), f"{org.fitness:.2f}", org.to_formula(), org.get_dna_hash()[:8]]
            for col, text in enumerate(data):
                item = QTableWidgetItem(text)
                item.setBackground(QColor(255, 230, 150))
                self.table.setItem(i, col, item)

    def _reconstruct(self, row):
        s = NodeFactory.from_dict(json.loads(row['s_tree']))
        h = NodeFactory.from_dict(json.loads(row['h_tree']))
        b = NodeFactory.from_dict(json.loads(row['b_tree']))
        org = Organism(s, h, b, 0, 0, 0)
        org.fitness = row['fitness']
        return org

    def _spawn_new_organism(self):
        s = self.simulation.generator.generate('SKELETON')
        h = self.simulation.generator.generate('HEART')
        b = self.simulation.generator.generate('BRAIN')
        return Organism(s, h, b, uuid.uuid4().int, uuid.uuid4().int, uuid.uuid4().int)
