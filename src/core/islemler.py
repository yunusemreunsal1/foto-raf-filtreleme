
import numpy as np
from PIL import Image, ImageFilter
from PIL import ImageDraw, ImageFont


def yukle(yol: str) -> np.ndarray:
    """Fotoğrafı dosyadan açar ve RGB formatında NumPy dizisine dönüştürür."""
    return np.array(Image.open(yol).convert("RGB"))


def kaydet(d: np.ndarray, yol: str) -> None:
    """NumPy dizisini fotoğraf dosyası olarak kaydeder."""
    Image.fromarray(d.astype(np.uint8)).save(yol)


def gri(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı gri tonlamaya dönüştürür."""
    g = (
        0.299 * d[:, :, 0]
        + 0.587 * d[:, :, 1]
        + 0.114 * d[:, :, 2]
    )

    g = g.astype(np.uint8)

    return np.stack([g, g, g], axis=2)


def parlaklik(d: np.ndarray, miktar: int) -> np.ndarray:
    """Fotoğrafın parlaklığını artırır veya azaltır."""
    sonuc = d.astype(np.int16) + miktar
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def negatif(d: np.ndarray) -> np.ndarray:
    """Fotoğrafın renklerini negatife dönüştürür."""
    return (255 - d).astype(np.uint8)


def esik(d: np.ndarray, t: int = 128) -> np.ndarray:
    """Fotoğrafı eşik değerine göre siyah-beyaza dönüştürür."""
    g = gri(d)[:, :, 0]
    bw = np.where(g >= t, 255, 0).astype(np.uint8)

    return np.stack([bw, bw, bw], axis=2)


def sepya(d: np.ndarray) -> np.ndarray:
    """Fotoğrafa sepya efekti uygular."""
    r = d[:, :, 0]
    g = d[:, :, 1]
    b = d[:, :, 2]

    yr = 0.393 * r + 0.769 * g + 0.189 * b
    yg = 0.349 * r + 0.686 * g + 0.168 * b
    yb = 0.272 * r + 0.534 * g + 0.131 * b

    sonuc = np.stack([yr, yg, yb], axis=2)

    return np.clip(sonuc, 0, 255).astype(np.uint8)


def bulanik(d: np.ndarray, yaricap: int = 3) -> np.ndarray:
    """Fotoğrafa Gaussian bulanıklaştırma uygular."""
    im = Image.fromarray(d)
    sonuc = im.filter(ImageFilter.GaussianBlur(yaricap))

    return np.array(sonuc)


def kenar(d: np.ndarray) -> np.ndarray:
    """Fotoğraftaki kenarları belirginleştirir."""
    im = Image.fromarray(d).convert("L")
    sonuc = im.filter(ImageFilter.FIND_EDGES)

    kenarlar = np.array(sonuc).astype(np.uint8)

    return np.stack([kenarlar, kenarlar, kenarlar], axis=2)


def keskinlestir(d: np.ndarray) -> np.ndarray:
    """Fotoğrafın keskinliğini artırır."""
    im = Image.fromarray(d)
    sonuc = im.filter(ImageFilter.SHARPEN)

    return np.array(sonuc)


def dondur(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı saat yönünde 90 derece döndürür."""
    return np.rot90(d, k=-1).copy()


def aynala(d: np.ndarray) -> np.ndarray:
    """Fotoğrafı yatay olarak aynalar."""
    return np.fliplr(d).copy()


def damga(d: np.ndarray, metin: str = "© Foto Filtre") -> np.ndarray:
    """Fotoğrafın sağ alt köşesine yarı saydam damga ekler."""
    im = Image.fromarray(d).convert("RGBA")

    katman = Image.new("RGBA", im.size, (0, 0, 0, 0))
    cizim = ImageDraw.Draw(katman)

    font = ImageFont.load_default()

    kutu = cizim.textbbox((0, 0), metin, font=font)
    yazi_genisligi = kutu[2] - kutu[0]
    yazi_yuksekligi = kutu[3] - kutu[1]

    x = im.width - yazi_genisligi - 25
    y = im.height - yazi_yuksekligi - 25

    cizim.rectangle(
        (
            x - 10,
            y - 8,
            x + yazi_genisligi + 10,
            y + yazi_yuksekligi + 8
        ),
        fill=(0, 0, 0, 120)
    )

    cizim.text(
        (x, y),
        metin,
        font=font,
        fill=(255, 255, 255, 220)
    )

    sonuc = Image.alpha_composite(im, katman).convert("RGB")

    return np.array(sonuc)
