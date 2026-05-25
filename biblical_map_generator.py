#!/usr/bin/env python3
"""
Biblical Map Generator v3.2 - EXPANDED REGIONS
- Added: Europe (Paul's travels)
- Added: Greece (Thessalonica, Athens, Corinth)
- Added: Asia Minor + Israel (combined view)
- Added: Roman Empire (full Mediterranean)
- Added more cities to existing regions
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
try:
    import cartopy.crs as ccrs
    import cartopy.feature as cfeature
    CARTOPY_AVAILABLE = True
except ImportError:
    CARTOPY_AVAILABLE = False

class BiblicalMapGenerator:
    """Map generation with expanded regions"""
    
    def __init__(self):
        self.regions = {
            'israel_palestine': {
                'name': 'Ancient Israel & Palestine',
                'extent': [34.2, 35.9, 29.5, 33.3],
                'cities': {
                    'Jerusalem': (35.2163, 31.7683),
                    'Bethlehem': (35.2033, 31.7054),
                    'Nazareth': (35.2983, 32.7022),
                    'Jericho': (35.4444, 31.8667),
                    'Hebron': (35.0938, 31.5326),
                    'Beersheba': (34.7913, 31.2520),
                    'Capernaum': (35.5792, 32.8789),
                    'Bethany': (35.2594, 31.7697),
                    'Joppa': (34.7518, 32.0543),
                    'Caesarea': (34.8925, 32.5014),
                    'Samaria': (35.1906, 32.2761),
                    'Tiberias': (35.5372, 32.7956),
                    'Bethsaida': (35.6306, 32.9075),
                    'Cana': (35.3392, 32.7467),
                    'Emmaus': (34.9894, 31.8403),
                }
            },

        	'arabia': {
    			'name': 'Arabia',
    			'extent': [34.0, 56.0, 12.0, 32.0],  # lon_min, lon_max, lat_min, lat_max
    			'cities': {
        			'Damascus': (36.2919, 33.5138),
        			'Petra': (35.4444, 30.3285),
        			# Add more cities as needed
    			}
			},
            
            'asia_minor': {
                'name': 'Asia Minor (Turkey)',
                'extent': [26.0, 37.0, 36.0, 41.0],
                'cities': {
                    'Ephesus': (27.3419, 37.9395),
                    'Smyrna': (27.1428, 38.4237),
                    'Pergamum': (27.1848, 39.1317),
                    'Thyatira': (27.8403, 38.9231),
                    'Sardis': (28.0394, 38.4878),
                    'Philadelphia': (28.2250, 38.3536),
                    'Laodicea': (29.1056, 37.8356),
                    'Colossae': (29.2597, 37.7939),
                    'Antioch': (36.1612, 36.2014),
                    'Tarsus': (34.8956, 36.9178),
                    'Iconium': (32.4846, 37.8714),
                    'Lystra': (32.5289, 37.6417),
                    'Derbe': (33.2667, 37.3500),
                    'Troas': (26.0778, 39.7758),
                    'Miletus': (27.2789, 37.5297),
                    'Attalia': (30.7133, 36.8969),
                }
            },
            
            'asia_minor_israel': {
                'name': 'Asia Minor & Israel Combined',
                'extent': [26.0, 37.0, 29.5, 41.0],
                'cities': {
                    # Asia Minor cities
                    'Ephesus': (27.3419, 37.9395),
                    'Antioch': (36.1612, 36.2014),
                    'Tarsus': (34.8956, 36.9178),
                    'Iconium': (32.4846, 37.8714),
                    'Lystra': (32.5289, 37.6417),
                    'Derbe': (33.2667, 37.3500),
                    # Israel cities
                    'Jerusalem': (35.2163, 31.7683),
                    'Caesarea': (34.8925, 32.5014),
                    'Damascus': (36.2919, 33.5138),
                }
            },
            
            'greece': {
                'name': 'Ancient Greece',
                'extent': [19.0, 28.0, 35.0, 42.0],
                'cities': {
                    'Athens': (23.7275, 37.9838),
                    'Corinth': (22.9345, 37.9062),
                    'Thessalonica': (22.9444, 40.6401),
                    'Philippi': (24.2867, 41.0136),
                    'Berea': (22.2019, 40.5211),
                    'Sparta': (22.4303, 37.0742),
                    'Delphi': (22.5014, 38.4825),
                    'Olympia': (21.6300, 37.6381),
                    'Crete': (25.1333, 35.2401),
                    'Rhodes': (28.2258, 36.4341),
                    'Patmos': (26.5478, 37.3089),
                }
            },
            
            'europe_pauls_journey': {
                'name': "Europe - Paul's Missionary Journeys",
                'extent': [10.0, 37.0, 35.0, 46.0],
                'cities': {
                    # Italy
                    'Rome': (12.4964, 41.9028),
                    'Puteoli': (14.1211, 40.8267),
                    'Three Taverns': (12.6500, 41.5500),
                    # Greece
                    'Athens': (23.7275, 37.9838),
                    'Corinth': (22.9345, 37.9062),
                    'Thessalonica': (22.9444, 40.6401),
                    'Philippi': (24.2867, 41.0136),
                    'Berea': (22.2019, 40.5211),
                    # Asia Minor
                    'Ephesus': (27.3419, 37.9395),
                    'Troas': (26.0778, 39.7758),
                    'Antioch': (36.1612, 36.2014),
                    # Islands
                    'Malta': (14.5146, 35.8997),
                    'Crete': (25.1333, 35.2401),
                    'Cyprus': (33.3667, 35.1667),
                }
            },
            
            'mesopotamia': {
                'name': 'Mesopotamia',
                'extent': [39.0, 48.0, 30.0, 37.5],
                'cities': {
                    'Babylon': (44.4208, 32.5355),
                    'Ur': (46.1039, 30.9625),
                    'Nineveh': (43.1520, 36.3600),
                    'Haran': (39.0333, 36.8667),
                    'Susa': (48.2583, 32.1897),
                    'Erech': (45.6361, 31.3244),
                    'Akkad': (44.1078, 33.1036),
                    'Assur': (43.2597, 35.4589),
                    'Persepolis': (52.8906, 29.9344),
                }
            },
            
            'egypt': {
                'name': 'Ancient Egypt',
                'extent': [29.5, 34.5, 23.0, 31.5],
                'cities': {
                    'Memphis': (31.2500, 29.8442),
                    'Thebes': (32.6396, 25.7189),
                    'Alexandria': (29.9187, 31.2001),
                    'Goshen': (31.8333, 30.6667),
                    'On (Heliopolis)': (31.2994, 30.1281),
                    'Pi-Rameses': (31.8167, 30.7833),
                    'Tahpanhes': (32.0500, 30.9667),
                }
            },
            
            'roman_empire': {
                'name': 'Roman Empire - Full Mediterranean',
                'extent': [5.0, 40.0, 28.0, 46.0],
                'cities': {
                    # Italy
                    'Rome': (12.4964, 41.9028),
                    # Spain
                    'Tarragona': (1.2547, 41.1189),
                    # North Africa
                    'Carthage': (10.3233, 36.8528),
                    'Alexandria': (29.9187, 31.2001),
                    # Greece
                    'Athens': (23.7275, 37.9838),
                    'Corinth': (22.9345, 37.9062),
                    'Thessalonica': (22.9444, 40.6401),
                    # Asia Minor
                    'Ephesus': (27.3419, 37.9395),
                    'Antioch': (36.1612, 36.2014),
                    # Israel
                    'Jerusalem': (35.2163, 31.7683),
                    # Islands
                    'Sicily': (14.0153, 37.5999),
                    'Crete': (25.1333, 35.2401),
                    'Cyprus': (33.3667, 35.1667),
                }
            },
            
            'mediterranean': {
                'name': 'Mediterranean World',
                'extent': [10.0, 37.0, 31.0, 43.0],
                'cities': {
                    'Rome': (12.4964, 41.9028),
                    'Athens': (23.7275, 37.9838),
                    'Corinth': (22.9345, 37.9062),
                    'Jerusalem': (35.2163, 31.7683),
                    'Alexandria': (29.9187, 31.2001),
                    'Antioch': (36.1612, 36.2014),
                    'Ephesus': (27.3419, 37.9395),
                    'Carthage': (10.3233, 36.8528),
                }
            }
        }
    
    def generate_map_with_cartopy(self, region_name, cities_to_highlight=None, 
                                  title=None, show_all_cities=True, 
                                  custom_markers=None, figsize=(14, 10)):
        """Generate map using Cartopy with real geographical features"""
        
        region = self.regions[region_name]
        lon_min, lon_max, lat_min, lat_max = region['extent']
        
        fig = plt.figure(figsize=figsize)
        ax = plt.axes(projection=ccrs.PlateCarree())
        ax.set_extent([lon_min, lon_max, lat_min, lat_max], crs=ccrs.PlateCarree())
        
        # Add real map features
        ax.add_feature(cfeature.LAND, facecolor='#F5E6D3', edgecolor='none')
        ax.add_feature(cfeature.OCEAN, facecolor='#A8D8EA')
        ax.add_feature(cfeature.COASTLINE, linewidth=1.5, edgecolor='#4A90A4')
        ax.add_feature(cfeature.BORDERS, linewidth=1, edgecolor='gray', linestyle=':')
        ax.add_feature(cfeature.LAKES, facecolor='#A8D8EA', edgecolor='#4A90A4')
        ax.add_feature(cfeature.RIVERS, edgecolor='#4A90A4', linewidth=0.8)
        
        gl = ax.gridlines(draw_labels=True, linewidth=0.5, color='gray', 
                         alpha=0.5, linestyle=':')
        gl.top_labels = False
        gl.right_labels = False
        
        # Determine cities to plot
        cities_to_plot = {}
        if cities_to_highlight:
            cities_to_plot = {k: v for k, v in region['cities'].items() 
                            if k in cities_to_highlight}
        elif show_all_cities:
            cities_to_plot = region['cities']
        
        # Plot cities
        for city_name, (lon, lat) in cities_to_plot.items():
            is_highlighted = (cities_to_highlight is not None and 
                            city_name in cities_to_highlight)
            
            if is_highlighted:
                color = '#DC143C'
                size = 120
                label_size = 11
                label_weight = 'bold'
            else:
                color = '#696969'
                size = 60
                label_size = 9
                label_weight = 'normal'
            
            ax.scatter(lon, lat, s=size, c=color, marker='o',
                      edgecolors='black', linewidth=1.5,
                      alpha=0.95, zorder=5, transform=ccrs.PlateCarree())
            
            ax.text(lon, lat + 0.15, city_name,
                   fontsize=label_size, weight=label_weight,
                   ha='center', va='bottom',
                   bbox=dict(boxstyle='round,pad=0.4',
                            facecolor='white',
                            edgecolor='black',
                            linewidth=1.0,
                            alpha=0.92),
                   zorder=6, transform=ccrs.PlateCarree())
        
        # Custom markers
        if custom_markers:
            for label, (lon, lat) in custom_markers.items():
                ax.scatter(lon, lat, s=150, c='#4169E1', marker='*',
                          edgecolors='black', linewidth=1.5,
                          alpha=0.95, zorder=5, transform=ccrs.PlateCarree())
                ax.text(lon, lat + 0.15, label,
                       fontsize=11, weight='bold', color='#00008B',
                       ha='center', va='bottom',
                       bbox=dict(boxstyle='round,pad=0.4',
                                facecolor='#FFFFE0',
                                edgecolor='#4169E1',
                                linewidth=1.3,
                                alpha=0.95),
                       zorder=6, transform=ccrs.PlateCarree())
        
        map_title = title if title else region['name']
        plt.title(map_title, fontsize=18, weight='bold', pad=20)
        
        ax.text(0.96, 0.96, 'N\n↑', transform=ax.transAxes,
               fontsize=16, weight='bold', ha='center', va='center',
               bbox=dict(boxstyle='circle,pad=0.3', facecolor='white',
                        edgecolor='black', linewidth=1.5))
        
        plt.tight_layout()
        return fig, ax
    
    def generate_map_simple(self, region_name, cities_to_highlight=None, 
                           title=None, show_all_cities=True, 
                           custom_markers=None, figsize=(14, 10)):
        """Simple fallback if Cartopy not available"""
        
        region = self.regions[region_name]
        lon_min, lon_max, lat_min, lat_max = region['extent']
        
        fig, ax = plt.subplots(figsize=figsize)
        ax.set_facecolor('#A8D8EA')
        ax.set_xlim(lon_min, lon_max)
        ax.set_ylim(lat_min, lat_max)
        ax.set_aspect('equal')
        
        ax.text(0.5, 0.98, 'Install Cartopy for real maps!\npip install cartopy',
               transform=ax.transAxes, ha='center', va='top',
               fontsize=12, bbox=dict(facecolor='yellow', alpha=0.8))
        
        cities_to_plot = {}
        if cities_to_highlight:
            cities_to_plot = {k: v for k, v in region['cities'].items() 
                            if k in cities_to_highlight}
        elif show_all_cities:
            cities_to_plot = region['cities']
        
        for city_name, (lon, lat) in cities_to_plot.items():
            is_highlighted = (cities_to_highlight is not None and 
                            city_name in cities_to_highlight)
            color = '#DC143C' if is_highlighted else '#696969'
            size = 120 if is_highlighted else 60
            
            ax.scatter(lon, lat, s=size, c=color, marker='o',
                      edgecolors='black', linewidth=1.5, alpha=0.95, zorder=5)
            ax.text(lon, lat + 0.15, city_name,
                   fontsize=11 if is_highlighted else 9,
                   weight='bold' if is_highlighted else 'normal',
                   ha='center', va='bottom',
                   bbox=dict(boxstyle='round,pad=0.4', facecolor='white',
                            edgecolor='black', alpha=0.92), zorder=6)
        
        if custom_markers:
            for label, (lon, lat) in custom_markers.items():
                ax.scatter(lon, lat, s=150, c='#4169E1', marker='*',
                          edgecolors='black', linewidth=1.5, alpha=0.95, zorder=5)
                ax.text(lon, lat + 0.15, label, fontsize=11, weight='bold',
                       color='#00008B', ha='center', va='bottom',
                       bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFFFE0',
                                edgecolor='#4169E1', alpha=0.95), zorder=6)
        
        ax.grid(True, linestyle=':', alpha=0.3, color='gray')
        ax.set_xlabel('Longitude', fontsize=11, weight='bold')
        ax.set_ylabel('Latitude', fontsize=11, weight='bold')
        ax.set_title(title or region['name'], fontsize=18, weight='bold', pad=20)
        
        plt.tight_layout()
        return fig, ax
    
    def generate_map(self, region_name, cities_to_highlight=None, title=None,
                     show_all_cities=True, custom_markers=None, figsize=(14, 10)):
        """Main map generation function"""
        if CARTOPY_AVAILABLE:
            return self.generate_map_with_cartopy(region_name, cities_to_highlight,
                                                 title, show_all_cities, 
                                                 custom_markers, figsize)
        else:
            return self.generate_map_simple(region_name, cities_to_highlight,
                                           title, show_all_cities, 
                                           custom_markers, figsize)


class BiblicalMapGUI:
    """GUI Application"""
    
    def __init__(self, root):
        self.root = root
        title_text = "Biblical Map Generator v3.2 - Expanded Regions"
        if CARTOPY_AVAILABLE:
            title_text += " (Real Maps)"
        self.root.title(title_text)
        self.root.geometry("1200x800")
        
        self.generator = BiblicalMapGenerator()
        self.current_figure = None
        self.custom_markers = {}
        
        ttk.Style().theme_use('clam')
        self.setup_ui()
        self.populate_cities()
    
    def setup_ui(self):
        main = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        left = ttk.Frame(main, width=300)
        main.add(left, weight=0)
        right = ttk.Frame(main)
        main.add(right, weight=1)
        
        ttk.Label(left, text="Region:", font=('Arial', 10, 'bold')).pack(
            pady=(10,5), anchor='w', padx=10)
        self.region_var = tk.StringVar(value='israel_palestine')
        combo = ttk.Combobox(left, textvariable=self.region_var, state='readonly',
                            values=[
                                'israel_palestine',
                                'arabia',
                                'asia_minor',
                                'asia_minor_israel',
                                'greece',
                                'europe_pauls_journey',
                                'mesopotamia',
                                'egypt',
                                'roman_empire',
                                'mediterranean'
                            ])
        combo.pack(fill=tk.X, padx=10, pady=5)
        combo.bind('<<ComboboxSelected>>', lambda e: self.populate_cities())
        
        ttk.Label(left, text="Map Title:", font=('Arial', 10, 'bold')).pack(
            pady=(10,5), anchor='w', padx=10)
        self.title_var = tk.StringVar()
        ttk.Entry(left, textvariable=self.title_var).pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(left, text="Cities to Highlight:", font=('Arial', 10, 'bold')).pack(
            pady=(10,5), anchor='w', padx=10)
        ttk.Label(left, text="(Ctrl+Click for multiple)", 
                 font=('Arial', 8), foreground='gray').pack(anchor='w', padx=10)
        
        f = ttk.Frame(left)
        f.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        sb = ttk.Scrollbar(f)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        self.city_listbox = tk.Listbox(f, selectmode=tk.MULTIPLE,
                                       yscrollcommand=sb.set, height=10)
        self.city_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.config(command=self.city_listbox.yview)
        
        self.all_cities_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(left, text="Show all cities (grayed out)",
                       variable=self.all_cities_var).pack(anchor='w', padx=20, pady=5)
        
        ttk.Label(left, text="Custom Marker:", font=('Arial', 10, 'bold')).pack(
            pady=(10,5), anchor='w', padx=10)
        self.marker_label = tk.StringVar()
        ttk.Entry(left, textvariable=self.marker_label).pack(fill=tk.X, padx=10, pady=2)
        
        cf = ttk.Frame(left)
        cf.pack(fill=tk.X, padx=10, pady=2)
        ttk.Label(cf, text="Lon:").pack(side=tk.LEFT)
        self.marker_lon = tk.StringVar()
        ttk.Entry(cf, textvariable=self.marker_lon, width=8).pack(side=tk.LEFT, padx=5)
        ttk.Label(cf, text="Lat:").pack(side=tk.LEFT)
        self.marker_lat = tk.StringVar()
        ttk.Entry(cf, textvariable=self.marker_lat, width=8).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(left, text="+ Add Marker",
                  command=self.add_marker).pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Button(left, text="📍 Generate Map",
                  command=self.generate).pack(fill=tk.X, padx=10, pady=15)
        
        ef = ttk.Frame(left)
        ef.pack(fill=tk.X, padx=10, pady=5)
        ttk.Button(ef, text="💾 PNG",
                  command=self.save_png).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,5))
        ttk.Button(ef, text="💾 PDF",
                  command=self.save_pdf).pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.canvas_frame = ttk.Frame(right)
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        ttk.Label(self.canvas_frame, 
                 text="Select region and generate map\n\n"
                      "NEW REGIONS:\n"
                      "• Europe (Paul's Journeys)\n"
                      "• Greece (Thessalonica, Athens)\n"
                      "• Asia Minor + Israel\n"
                      "• Roman Empire (Full Med)",
                 font=('Arial', 11), justify=tk.CENTER).pack(expand=True)
    
    def populate_cities(self):
        region_key = self.region_var.get()
        region = self.generator.regions[region_key]
        self.city_listbox.delete(0, tk.END)
        for city in sorted(region['cities'].keys()):
            self.city_listbox.insert(tk.END, city)
    
    def add_marker(self):
        try:
            label = self.marker_label.get().strip()
            lon = float(self.marker_lon.get())
            lat = float(self.marker_lat.get())
            if not label:
                messagebox.showwarning("Missing Label", "Enter a marker label")
                return
            self.custom_markers[label] = (lon, lat)
            messagebox.showinfo("Added", f"{label} at ({lon}, {lat})")
            self.marker_label.set("")
            self.marker_lon.set("")
            self.marker_lat.set("")
        except ValueError:
            messagebox.showerror("Error", "Longitude and Latitude must be numbers")
    
    def generate(self):
        try:
            region_key = self.region_var.get()
            title = self.title_var.get() or None
            selected = self.city_listbox.curselection()
            cities = [self.city_listbox.get(i) for i in selected] if selected else None
            show_all = self.all_cities_var.get()
            
            fig, ax = self.generator.generate_map(
                region_name=region_key,
                cities_to_highlight=cities,
                title=title,
                show_all_cities=show_all,
                custom_markers=self.custom_markers if self.custom_markers else None,
                figsize=(11, 8)
            )
            
            for widget in self.canvas_frame.winfo_children():
                widget.destroy()
            
            canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
            self.current_figure = fig
        except Exception as e:
            messagebox.showerror("Error", f"Failed: {str(e)}")
    
    def save_png(self):
        if not self.current_figure:
            messagebox.showwarning("No Map", "Generate a map first")
            return
        f = filedialog.asksaveasfilename(defaultextension=".png",
                                        filetypes=[("PNG", "*.png")])
        if f:
            self.current_figure.savefig(f, dpi=300, bbox_inches='tight', facecolor='white')
            messagebox.showinfo("Saved", f)
    
    def save_pdf(self):
        if not self.current_figure:
            messagebox.showwarning("No Map", "Generate a map first")
            return
        f = filedialog.asksaveasfilename(defaultextension=".pdf",
                                        filetypes=[("PDF", "*.pdf")])
        if f:
            self.current_figure.savefig(f, dpi=300, bbox_inches='tight', facecolor='white')
            messagebox.showinfo("Saved", f)


if __name__ == "__main__":
    root = tk.Tk()
    app = BiblicalMapGUI(root)
    root.mainloop()
