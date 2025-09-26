import tkinter as tk
from tkinter import ttk
from .app_tab_handler import AppTabHandler
from .general_metrics_tab import GeneralMetricsTab
from .mission_list_tab import MissionListTab
from .file_selector_window import FileSelectorWindow
from .users_tab import UsersTab
from .chart_tab import ChartTab
from .resources_tab import ResourcesTab
from .filter_tab import FilterTab
from domain.get_missions import get_missions


class MissionsApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Analizador de Misiones Espaciales")
        self.root.geometry("900x250")
        self.root.configure(bg='#B9E5E8')
        
        # Configure modern style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.__configure_styles()
        
        # launch picker
        FileSelectorWindow(self.root, self.__continue_to_gui)

    def __continue_to_gui(self, filename=None):
        if not filename:
            print("No file selected")
            # TODO: display GUI error
            return

        try:
            with open(filename, "r", encoding="utf-8") as file:
                missions = get_missions(file.read())
                # TODO: pass missions to tabs
        except Exception as e:
            print(f"Error: {e}")
            # TODO: display GUI error
            return

        self.root.withdraw()
        self.__set_main_window(missions)

    def __configure_styles(self):
        """Configure UI styles"""
        # Main notebook configuration
        self.style.configure('TNotebook', 
                           background='#B9E5E8', 
                           borderwidth=0,
                           relief='flat',
                           highlightthickness=0)
        
        # Tab styles
        self.style.configure('TNotebook.Tab', 
                           background='#DFF2EB', 
                           foreground='#4A628A',
                           padding=[24, 12],
                           font=('Segoe UI', 10),
                           borderwidth=0,
                           relief='flat',
                           focuscolor='none')
        self.style.map('TNotebook.Tab',
                      background=[('selected', '#7AB2D3'), ('active', '#B9E5E8')],
                      foreground=[('selected', 'white'), ('active', '#4A628A')])
        
        # Treeview styles
        self.style.configure('Treeview', 
                           background='#DFF2EB',
                           foreground='#4A628A',
                           rowheight=28,
                           fieldbackground='#DFF2EB',
                           font=('Segoe UI', 9),
                           borderwidth=1,
                           relief='solid')
        self.style.configure('Treeview.Heading', 
                           background='#7AB2D3',
                           foreground='white',
                           font=('Segoe UI', 10, 'bold'),
                           borderwidth=0,
                           relief='flat')
        self.style.map('Treeview', 
                      background=[('selected', '#7AB2D3')],
                      foreground=[('selected', 'white')])
        
        # Frame styles - layered design
        self.style.configure('TFrame', background='#B9E5E8')
        self.style.configure('Card.TFrame', 
                           background='#DFF2EB',
                           borderwidth=0,
                           relief='flat')
        
        # Label styles
        self.style.configure('TLabel', 
                           background='#B9E5E8',
                           foreground='#4A628A',
                           font=('Segoe UI', 10))
        self.style.configure('Title.TLabel', 
                           background='#B9E5E8',
                           foreground='#4A628A',
                           font=('Segoe UI', 16, 'bold'))
        self.style.configure('Subtitle.TLabel', 
                           background='#DFF2EB',
                           foreground='#4A628A',
                           font=('Segoe UI', 11, 'bold'))
        self.style.configure('Info.TLabel', 
                           background='#B9E5E8',
                           foreground='#7AB2D3',
                           font=('Segoe UI', 9))
        
        # Combobox styles - modern accent
        self.style.configure('TCombobox',
                           fieldbackground='#DFF2EB',
                           background='#7AB2D3',
                           foreground='#4A628A',
                           borderwidth=1,
                           relief='solid')
        
        # Button styles for future use
        self.style.configure('TButton',
                           background='#7AB2D3',
                           foreground='white',
                           font=('Segoe UI', 10),
                           borderwidth=0,
                           focuscolor='none')
        self.style.map('TButton',
                      background=[('active', '#4A628A')])

    def __set_main_window(self, missions):
        main_window = tk.Toplevel(self.root)
        main_window.title("Sistema de Análisis de Misiones")
        main_window.geometry("1400x800")
        main_window.configure(bg='#B9E5E8')
        
        # Add header
        header_frame = tk.Frame(main_window, bg='#7AB2D3', height=100)
        header_frame.pack(fill='x', padx=20, pady=(20, 0))
        
        # Title section
        title_frame = tk.Frame(header_frame, bg='#7AB2D3')
        title_frame.pack(expand=True, fill='both')
        
        header_label = tk.Label(title_frame, 
                               text="Sistema de Análisis de Misiones", 
                               bg='#7AB2D3', 
                               fg='white',
                               font=('Segoe UI', 20, 'bold'))
        header_label.pack(pady=(20, 8))
        
        # Add mission statistics as subtitle
        successful_count = sum(1 for m in missions if m.status and m.status.lower() in ['true', 'ok', 'completado', 'exitoso', 'success'])
        success_rate = (successful_count / len(missions) * 100) if missions else 0
        
        stats_text = f"Misiones cargadas: {len(missions)} | Tasa de éxito: {success_rate:.1f}% | Base de datos actualizada"
        mission_count_label = tk.Label(title_frame,
                                     text=stats_text,
                                     bg='#7AB2D3',
                                     fg='white',
                                     font=('Segoe UI', 12, 'bold'))
        mission_count_label.pack(pady=(0, 20))

        self.tab_handler = AppTabHandler(main_window, missions)
        self.tab_handler.set_tabs(
            [
                GeneralMetricsTab,
                MissionListTab,
                UsersTab,
                ResourcesTab,
                ChartTab,
                FilterTab,
            ]
        )

        main_window.wait_window()
        self.root.destroy()

    def run(self):
        """Run the application"""
        self.root.mainloop()
