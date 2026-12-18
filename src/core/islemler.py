
import numpy as np
from PIL import Image


def yukle(yol: str) -> np.ndarray:
    """Fotoğrafı dosyadan açar ve RGB formatında NumPy dizisine dönüştürür."""
    return np.array(Image.open(yol).convert("RGB"))


def kaydet(d: np.ndarray, yol: str) -> None:
    """NumPy dizisini fotoğraf dosyası olarak kaydeder."""
    Image.fromarray(d.astype(np.uint8)).save(yol)
