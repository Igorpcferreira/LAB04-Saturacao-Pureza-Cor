# LAB04 - Saturação e pureza da cor (Canal S no HSV)

Laboratório 04 — **Importância da Separação de Canais: papel do canal S (Saturação)** usando **Python + OpenCV (cv2)**.

> **Objetivo:** demonstrar como o canal **S** ajuda a analisar **intensidade/pureza da cor** com menor dependência da iluminação, comparando com o canal **V** (brilho).

## O que este projeto faz (requisitos do enunciado)

1. Usa uma imagem com **variações de iluminação/sombras** (`entardecer02.jpg`).
2. Converte a imagem de **BGR → HSV**.
3. Separa os canais **H**, **S** e **V**.
4. Exibe **S** e **V** separadamente como imagens em **escala de cinza**.
5. Inclui comentários no código com a análise pedida:
   - Por que **V** é fortemente influenciado por sombras;
   - Como **S** se comporta em sombras profundas e por que isso ajuda com iluminação desigual;
   - Um exemplo de aplicação prática onde **S** é mais útil do que RGB.

## Estrutura de pastas

```
LAB04-Saturacao-Pureza-Cor/
├─ assets/
│  └─ entardecer02.jpg
├─ src/
│  └─ main.py
├─ requirements.txt
└─ .gitignore
```

## Como rodar

### Windows (PowerShell)

```bash
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py src\main.py
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

## Git (comandos + commit sugerido)


---

### Autor
Igor Ferreira
