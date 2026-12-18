
import numpy as np
from PIL import Image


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
