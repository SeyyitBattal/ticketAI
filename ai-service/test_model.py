from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL = "Qwen/Qwen3-0.6B-Base"
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL)


def generate(prompt: str, max_new_tokens: int) -> str:
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(
        **inputs, max_new_tokens=max_new_tokens, do_sample=False
    )
    # Çıktı prompt'u da içerir, sadece yeni kısmı al
    new_tokens = outputs[0][inputs["input_ids"].shape[1]:]
    return tokenizer.decode(new_tokens, skip_special_tokens=True)


print("--- Deney 1: Düz talimat ---")
print(generate("Bu talebin kategorisini söyle: Kargom hâlâ gelmedi.", 40))

print("--- Deney 2: Örnek vererek ---")
prompt = """Talep: Faturamda fazla ücret var.
Kategori: Fatura

Talep: Uygulama açılırken hata veriyor.
Kategori: Teknik

Talep: Paketim yanlış adrese gitti.
Kategori: Kargo

Talep: Çalışma saatleriniz nedir?
Kategori: Diğer

Talep: Siparişim üç gündür yolda, hâlâ gelmedi.
Kategori:"""
print(generate(prompt, 8).strip().split("\n")[0])