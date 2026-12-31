import time
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL = "Qwen/Qwen3-0.6B-Base"
CATEGORIES = ["Fatura", "Teknik", "Kargo", "Diğer"]

EXAMPLES = """Talep: Çalışma saatleriniz nedir?
Kategori: Diğer

Talep: Faturamda fazla ücret var.
Kategori: Fatura

Talep: Uygulama açılırken hata veriyor.
Kategori: Teknik

Talep: Paketim yanlış adrese gitti.
Kategori: Kargo

Talep: İade ettiğim ürünün parası hesabıma yatmadı.
Kategori: Fatura

Talep: Kurye kapıya gelmeden teslim edildi yazmış.
Kategori: Kargo

Talep: Toptan satış yapıyor musunuz?
Kategori: Diğer

Talep: Fotoğraf yüklerken sayfa donuyor.
Kategori: Teknik

"""

tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.float32)
model.eval()


@torch.no_grad()  # Eğitim yapmıyoruz, bellek tasarrufu sağlar
def score(prompt: str, category: str) -> float:
    prompt_ids = tokenizer(prompt).input_ids
    category_ids = tokenizer(f" {category}\n\n").input_ids

    logits = model(torch.tensor([prompt_ids + category_ids])).logits[0]
    log_probs = torch.log_softmax(logits.float(), dim=-1)

    # Her token'ın olasılığı, bir önceki pozisyonun tahmininde durur
    return sum(
        log_probs[len(prompt_ids) + i - 1, token].item()
        for i, token in enumerate(category_ids)
    )


def classify(text: str) -> dict:
    start = time.perf_counter()
    prompt = f"{EXAMPLES}Talep: {text}\nKategori:"
    scores = torch.tensor([score(prompt, c) for c in CATEGORIES])
    probs = torch.softmax(scores, dim=0).tolist()
    best = probs.index(max(probs))
    print(f"classify: {time.perf_counter() - start:.1f} sn", flush=True)
    return {
        "category": CATEGORIES[best],
        "scores": {c: round(p, 2) for c, p in zip(CATEGORIES, probs)},
    }


if __name__ == "__main__":  # Java'daki main metodu gibi
    tests = [
        "Siparişim üç gündür yolda, hâlâ gelmedi.",
        "Şifremi giriyorum ama sisteme giremiyorum.",
        "Kartımdan iki kez para çekilmiş.",
        "Mağazanız pazar günü açık mı?",
    ]
    for t in tests:
        print(t, "->", classify(t))