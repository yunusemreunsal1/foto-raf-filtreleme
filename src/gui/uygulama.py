
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

from src.core import islemler as F


class Uygulama:
    def __init__(self, kok):
        self.kok = kok
        self.kok.title("Mini Foto Filtre")
        self.kok.geometry("1100x750")
        self.kok.minsize(800, 600)

        self.orijinal = None
        self.taban = None
        self.dizi = None
        self.tk_resim = None

        # Üst araç çubuğu
        self.arac_cubugu = tk.Frame(self.kok, padx=10, pady=10)
        self.arac_cubugu.pack(fill="x")

        butonlar = [
            ("Fotoğraf Aç", self.ac),
            ("Sıfırla", self.sifirla),
            ("Döndür", self.dondur),
            ("Aynala", self.aynala),
            ("Kaydet", self.kaydet)
        ]

        for metin, komut in butonlar:
            tk.Button(
                self.arac_cubugu,
                text=metin,
                width=15,
                command=komut
            ).pack(side="left", padx=5)

        # Fotoğraf görüntüleme alanı
        self.resim_alani = tk.Frame(
            self.kok,
            bg="#333333",
            padx=10,
            pady=10
        )
        self.resim_alani.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        self.resim_etiketi = tk.Label(
            self.resim_alani,
            text="Görüntülemek için bir fotoğraf açın.",
            bg="#333333",
            fg="white",
            font=("Arial", 14)
        )
        self.resim_etiketi.pack(expand=True)

        # Filtre butonları
        self.filtre_cubugu = tk.Frame(
            self.kok,
            padx=10,
            pady=10
        )
        self.filtre_cubugu.pack(fill="x")

        filtreler = [
            ("Gri", F.gri),
            ("Negatif", F.negatif),
            ("Eşikle", F.esik),
            ("Sepya", F.sepya),
            ("Bulanık", F.bulanik),
            ("Kenar", F.kenar),
            ("Keskinleştir", F.keskinlestir)
        ]

        for metin, fonksiyon in filtreler:
            tk.Button(
                self.filtre_cubugu,
                text=metin,
                width=12,
                command=lambda f=fonksiyon: self.filtre_uygula(f)
            ).pack(side="left", padx=3)

        # Damga alanı
        self.damga_cubugu = tk.Frame(
            self.kok,
            padx=10,
            pady=10
        )
        self.damga_cubugu.pack(fill="x")

        tk.Label(
            self.damga_cubugu,
            text="Damga metni:"
        ).pack(side="left", padx=5)

        self.damga_metni = tk.Entry(
            self.damga_cubugu,
            width=24
        )
        self.damga_metni.insert(0, "© Foto Filtre")
        self.damga_metni.pack(side="left", padx=5)

        tk.Button(
            self.damga_cubugu,
            text="Damgala",
            command=self.damgala
        ).pack(side="left", padx=5)

        # Parlaklık ayar alanı
        self.parlaklik_cubugu = tk.Frame(
            self.kok,
            padx=10,
            pady=5
        )
        self.parlaklik_cubugu.pack(fill="x")

        tk.Label(
            self.parlaklik_cubugu,
            text="Parlaklık:"
        ).pack(side="left", padx=5)

        self.parlaklik_kaydirici = tk.Scale(
            self.parlaklik_cubugu,
            from_=-100,
            to=100,
            orient="horizontal",
            length=400,
            command=self.kaydir
        )
        self.parlaklik_kaydirici.set(0)
        self.parlaklik_kaydirici.pack(side="left", padx=5)

    def ac(self):
        yol = filedialog.askopenfilename(
            title="Fotoğraf Seç",
            filetypes=[
                ("Görsel Dosyaları", "*.png *.jpg *.jpeg *.bmp"),
                ("Tüm Dosyalar", "*.*")
            ]
        )

        if not yol:
            return

        try:
            self.orijinal = F.yukle(yol)
            self.taban = self.orijinal.copy()
            self.parlaklik_kaydirici.set(0)
            self.dizi = self.taban.copy()
            self.goster()

        except Exception as hata:
            messagebox.showerror(
                "Dosya Açma Hatası",
                f"Fotoğraf açılamadı:\n{hata}"
            )

    def sifirla(self):
        if self.orijinal is None:
            return

        self.taban = self.orijinal.copy()
        self.parlaklik_kaydirici.set(0)
        self.dizi = self.taban.copy()
        self.goster()

    def dondur(self):
        if self.taban is None:
            return

        self.taban = F.dondur(self.taban)
        self.parlaklik_kaydirici.set(0)
        self.dizi = self.taban.copy()
        self.goster()

    def aynala(self):
        if self.taban is None:
            return

        self.taban = F.aynala(self.taban)
        self.parlaklik_kaydirici.set(0)
        self.dizi = self.taban.copy()
        self.goster()

    def kaydet(self):
        if self.dizi is None:
            return

        yol = filedialog.asksaveasfilename(
            title="Fotoğrafı Kaydet",
            defaultextension=".png",
            filetypes=[
                ("PNG Dosyası", "*.png"),
                ("JPEG Dosyası", "*.jpg"),
                ("Tüm Dosyalar", "*.*")
            ]
        )

        if not yol:
            return

        try:
            F.kaydet(self.dizi, yol)
            messagebox.showinfo(
                "Başarılı",
                "Fotoğraf başarıyla kaydedildi."
            )

        except Exception as hata:
            messagebox.showerror(
                "Kaydetme Hatası",
                f"Fotoğraf kaydedilemedi:\n{hata}"
            )

    def filtre_uygula(self, fonksiyon):
        if self.taban is None:
            return

        self.taban = fonksiyon(self.taban)
        self.parlaklik_kaydirici.set(0)
        self.dizi = self.taban.copy()
        self.goster()

    def damgala(self):
        if self.taban is None:
            return

        metin = self.damga_metni.get().strip()

        if not metin:
            messagebox.showwarning(
                "Uyarı",
                "Lütfen bir damga metni girin."
            )
            return

        self.taban = F.damga(self.taban, metin)
        self.parlaklik_kaydirici.set(0)
        self.dizi = self.taban.copy()
        self.goster()

    def kaydir(self, deger):
        if self.taban is None:
            return

        miktar = int(float(deger))
        self.dizi = F.parlaklik(self.taban, miktar)
        self.goster()

    def goster(self):
        if self.dizi is None:
            return

        im = Image.fromarray(self.dizi)

        onizleme = im.copy()
        onizleme.thumbnail(
            (950, 570),
            Image.Resampling.LANCZOS
        )

        self.tk_resim = ImageTk.PhotoImage(onizleme)

        self.resim_etiketi.config(
            image=self.tk_resim,
            text=""
        )


def calistir():
    kok = tk.Tk()
    Uygulama(kok)
    kok.mainloop()
