"""
HEIC to JPG Converter
Basit ve kullanışlı bir HEIC görsel dönüştürücü
"""

import os
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path

try:
    from PIL import Image
    from pillow_heif import register_heif_opener
    register_heif_opener()
    HEIF_SUPPORT = True
except ImportError:
    HEIF_SUPPORT = False


class HeicConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HEIC → JPG Dönüştürücü")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        self.root.configure(bg="#1a1a2e")
        
        # Stil ayarları
        self.setup_styles()
        
        # Ana frame
        self.main_frame = tk.Frame(root, bg="#1a1a2e")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Başlık
        self.title_label = tk.Label(
            self.main_frame,
            text="🖼️ HEIC → JPG Dönüştürücü",
            font=("Segoe UI", 24, "bold"),
            fg="#e94560",
            bg="#1a1a2e"
        )
        self.title_label.pack(pady=(0, 20))
        
        # Dosya listesi frame
        self.list_frame = tk.Frame(self.main_frame, bg="#16213e", relief="flat")
        self.list_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Listbox ve scrollbar
        self.scrollbar = ttk.Scrollbar(self.list_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.file_listbox = tk.Listbox(
            self.list_frame,
            yscrollcommand=self.scrollbar.set,
            bg="#16213e",
            fg="#ffffff",
            font=("Segoe UI", 10),
            selectmode=tk.EXTENDED,
            relief="flat",
            highlightthickness=0,
            selectbackground="#e94560",
            selectforeground="#ffffff"
        )
        self.file_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.scrollbar.config(command=self.file_listbox.yview)
        
        # Placeholder text
        self.file_listbox.insert(tk.END, "  📂 Dosya eklemek için aşağıdaki butonu kullanın...")
        self.file_listbox.config(state=tk.DISABLED)
        
        # Dosya listesi
        self.files = []
        
        # Düğmeler frame
        self.button_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        self.button_frame.pack(fill=tk.X, pady=15)
        
        # Dosya Ekle butonu
        self.add_btn = tk.Button(
            self.button_frame,
            text="📁 Dosya Ekle",
            font=("Segoe UI", 11, "bold"),
            bg="#0f3460",
            fg="#ffffff",
            activebackground="#e94560",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            command=self.add_files
        )
        self.add_btn.pack(side=tk.LEFT, padx=5)
        
        # Klasör Ekle butonu
        self.add_folder_btn = tk.Button(
            self.button_frame,
            text="📂 Klasör Ekle",
            font=("Segoe UI", 11, "bold"),
            bg="#0f3460",
            fg="#ffffff",
            activebackground="#e94560",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            command=self.add_folder
        )
        self.add_folder_btn.pack(side=tk.LEFT, padx=5)
        
        # Temizle butonu
        self.clear_btn = tk.Button(
            self.button_frame,
            text="🗑️ Temizle",
            font=("Segoe UI", 11, "bold"),
            bg="#533483",
            fg="#ffffff",
            activebackground="#e94560",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10,
            command=self.clear_files
        )
        self.clear_btn.pack(side=tk.RIGHT, padx=5)
        
        # Kalite ayarı
        self.quality_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        self.quality_frame.pack(fill=tk.X, pady=10)
        
        self.quality_label = tk.Label(
            self.quality_frame,
            text="JPG Kalitesi:",
            font=("Segoe UI", 11),
            fg="#ffffff",
            bg="#1a1a2e"
        )
        self.quality_label.pack(side=tk.LEFT)
        
        self.quality_var = tk.IntVar(value=95)
        self.quality_scale = ttk.Scale(
            self.quality_frame,
            from_=10,
            to=100,
            variable=self.quality_var,
            orient=tk.HORIZONTAL,
            length=200,
            command=self.update_quality_label
        )
        self.quality_scale.pack(side=tk.LEFT, padx=10)
        
        self.quality_value_label = tk.Label(
            self.quality_frame,
            text="95%",
            font=("Segoe UI", 11, "bold"),
            fg="#e94560",
            bg="#1a1a2e",
            width=5
        )
        self.quality_value_label.pack(side=tk.LEFT)
        
        # Boyutlandırma ayarı
        self.resize_frame = tk.Frame(self.main_frame, bg="#1a1a2e")
        self.resize_frame.pack(fill=tk.X, pady=10)
        
        self.resize_var = tk.BooleanVar(value=False)
        self.resize_check = tk.Checkbutton(
            self.resize_frame,
            text="Boyutlandır:",
            variable=self.resize_var,
            font=("Segoe UI", 11),
            fg="#ffffff",
            bg="#1a1a2e",
            selectcolor="#16213e",
            activebackground="#1a1a2e",
            activeforeground="#ffffff",
            command=self.toggle_resize
        )
        self.resize_check.pack(side=tk.LEFT)
        
        self.height_label = tk.Label(
            self.resize_frame,
            text="Yükseklik:",
            font=("Segoe UI", 10),
            fg="#888888",
            bg="#1a1a2e"
        )
        self.height_label.pack(side=tk.LEFT, padx=(15, 5))
        
        self.height_var = tk.StringVar(value="3000")
        self.height_entry = tk.Entry(
            self.resize_frame,
            textvariable=self.height_var,
            font=("Segoe UI", 11),
            width=6,
            bg="#16213e",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
            state=tk.DISABLED
        )
        self.height_entry.pack(side=tk.LEFT)
        
        self.px_label = tk.Label(
            self.resize_frame,
            text="px (genişlik orantılı)",
            font=("Segoe UI", 10),
            fg="#888888",
            bg="#1a1a2e"
        )
        self.px_label.pack(side=tk.LEFT, padx=5)
        
        # İlerleme çubuğu
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            self.main_frame,
            variable=self.progress_var,
            maximum=100,
            mode='determinate',
            length=400
        )
        self.progress_bar.pack(fill=tk.X, pady=10)
        
        # Durum etiketi
        self.status_label = tk.Label(
            self.main_frame,
            text="Hazır",
            font=("Segoe UI", 10),
            fg="#888888",
            bg="#1a1a2e"
        )
        self.status_label.pack()
        
        # Dönüştür butonu
        self.convert_btn = tk.Button(
            self.main_frame,
            text="🚀 DÖNÜŞTÜR",
            font=("Segoe UI", 14, "bold"),
            bg="#e94560",
            fg="#ffffff",
            activebackground="#ff6b6b",
            activeforeground="#ffffff",
            relief="flat",
            cursor="hand2",
            padx=40,
            pady=12,
            command=self.start_conversion
        )
        self.convert_btn.pack(pady=15)
        
        # Kütüphane kontrolü
        if not HEIF_SUPPORT:
            self.show_library_warning()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "TProgressbar",
            troughcolor="#16213e",
            background="#e94560",
            darkcolor="#e94560",
            lightcolor="#e94560",
            bordercolor="#16213e"
        )
    
    def show_library_warning(self):
        messagebox.showwarning(
            "Kütüphane Eksik",
            "HEIC desteği için gerekli kütüphaneler yüklü değil!\n\n"
            "Lütfen şu komutu çalıştırın:\n"
            "pip install pillow pillow-heif"
        )
    
    def update_quality_label(self, value):
        self.quality_value_label.config(text=f"{int(float(value))}%")
    
    def toggle_resize(self):
        if self.resize_var.get():
            self.height_entry.config(state=tk.NORMAL)
            self.height_label.config(fg="#ffffff")
            self.px_label.config(fg="#ffffff")
        else:
            self.height_entry.config(state=tk.DISABLED)
            self.height_label.config(fg="#888888")
            self.px_label.config(fg="#888888")
    
    def add_files(self):
        files = filedialog.askopenfilenames(
            title="HEIC Dosyaları Seçin",
            filetypes=[
                ("HEIC Dosyaları", "*.heic *.HEIC *.heif *.HEIF"),
                ("Tüm Dosyalar", "*.*")
            ]
        )
        self.add_to_list(files)
    
    def add_folder(self):
        folder = filedialog.askdirectory(title="Klasör Seçin")
        if folder:
            heic_files = []
            for ext in ['*.heic', '*.HEIC', '*.heif', '*.HEIF']:
                heic_files.extend(Path(folder).glob(ext))
            self.add_to_list([str(f) for f in heic_files])
    
    def add_to_list(self, files):
        if not files:
            return
        
        # İlk ekleme ise placeholder'ı temizle
        if not self.files:
            self.file_listbox.config(state=tk.NORMAL)
            self.file_listbox.delete(0, tk.END)
        
        for file in files:
            if file not in self.files:
                self.files.append(file)
                filename = os.path.basename(file)
                self.file_listbox.insert(tk.END, f"  📷 {filename}")
        
        self.status_label.config(text=f"{len(self.files)} dosya seçildi")
    
    def clear_files(self):
        self.files = []
        self.file_listbox.config(state=tk.NORMAL)
        self.file_listbox.delete(0, tk.END)
        self.file_listbox.insert(tk.END, "  📂 Dosya eklemek için aşağıdaki butonu kullanın...")
        self.file_listbox.config(state=tk.DISABLED)
        self.progress_var.set(0)
        self.status_label.config(text="Hazır")
    
    def start_conversion(self):
        if not HEIF_SUPPORT:
            self.show_library_warning()
            return
        
        if not self.files:
            messagebox.showinfo("Bilgi", "Lütfen önce HEIC dosyaları ekleyin!")
            return
        
        # Çıktı klasörünü seç
        output_folder = filedialog.askdirectory(title="Kayıt Klasörü Seçin")
        if not output_folder:
            return
        
        # Boyutlandırma ayarlarını al
        resize_enabled = self.resize_var.get()
        target_height = 0
        if resize_enabled:
            try:
                target_height = int(self.height_var.get())
            except ValueError:
                messagebox.showerror("Hata", "Geçerli bir yükseklik değeri girin!")
                return
        
        # Dönüştürme işlemini ayrı thread'de başlat
        self.convert_btn.config(state=tk.DISABLED)
        thread = threading.Thread(
            target=self.convert_files,
            args=(output_folder, resize_enabled, target_height),
            daemon=True
        )
        thread.start()
    
    def convert_files(self, output_folder, resize_enabled, target_height):
        quality = self.quality_var.get()
        total = len(self.files)
        converted = 0
        errors = []
        
        for i, file_path in enumerate(self.files):
            try:
                self.root.after(0, lambda f=file_path: self.status_label.config(
                    text=f"Dönüştürülüyor: {os.path.basename(f)}"
                ))
                
                # Görüntüyü aç ve dönüştür
                with Image.open(file_path) as img:
                    # RGB moduna çevir (RGBA ise)
                    if img.mode in ('RGBA', 'P'):
                        img = img.convert('RGB')
                    
                    # Boyutlandırma uygula
                    if resize_enabled and target_height > 0:
                        orig_width, orig_height = img.size
                        if orig_height != target_height:
                            ratio = target_height / orig_height
                            new_width = int(orig_width * ratio)
                            img = img.resize((new_width, target_height), Image.LANCZOS)
                    
                    # Dosya adını oluştur
                    base_name = os.path.splitext(os.path.basename(file_path))[0]
                    output_path = os.path.join(output_folder, f"{base_name}.jpg")
                    
                    # Aynı isimde dosya varsa numara ekle
                    counter = 1
                    while os.path.exists(output_path):
                        output_path = os.path.join(output_folder, f"{base_name}_{counter}.jpg")
                        counter += 1
                    
                    # Kaydet
                    img.save(output_path, "JPEG", quality=quality)
                    converted += 1
                    
            except Exception as e:
                errors.append(f"{os.path.basename(file_path)}: {str(e)}")
            
            # İlerlemeyi güncelle
            progress = ((i + 1) / total) * 100
            self.root.after(0, lambda p=progress: self.progress_var.set(p))
        
        # Tamamlandı
        self.root.after(0, lambda: self.conversion_complete(converted, errors))
    
    def conversion_complete(self, converted, errors):
        self.convert_btn.config(state=tk.NORMAL)
        self.status_label.config(text=f"Tamamlandı! {converted} dosya dönüştürüldü.")
        
        if errors:
            error_msg = "\n".join(errors[:5])
            if len(errors) > 5:
                error_msg += f"\n... ve {len(errors) - 5} dosya daha"
            messagebox.showwarning(
                "Bazı Hatalar Oluştu",
                f"Dönüştürülen: {converted}\nHatalı: {len(errors)}\n\nHatalar:\n{error_msg}"
            )
        else:
            messagebox.showinfo(
                "Başarılı! ✅",
                f"{converted} dosya başarıyla JPG formatına dönüştürüldü!"
            )


def main():
    root = tk.Tk()
    app = HeicConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
