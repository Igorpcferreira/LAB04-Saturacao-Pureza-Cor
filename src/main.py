"""
LAB04 - Saturação e pureza da cor
Importância da separação de canais - Papel do canal S (Saturação)

Objetivo:
Demonstrar o uso do canal Saturação (S) para analisar a intensidade/pureza da cor,
independentemente da iluminação (sombras/variações de brilho).

Tarefas (enunciado):
1) Utilizar uma imagem com variações de iluminação/sombras.
2) Converter para HSV e separar H, S e V.
3) Exibir o canal S e o canal V separadamente.
4) Análise (comentário no código):
   - Por que o canal V é fortemente influenciado pelas sombras?
   - O que acontece com a saturação (S) em áreas de sombra profunda?
     Isso é útil para distinguir cores em iluminação desigual? Justifique.
5) Descrever brevemente uma aplicação prática onde analisar apenas S é mais eficaz
   do que analisar em RGB.

Notas:
- OpenCV lê em BGR e converte para HSV com cv2.cvtColor.
- H no OpenCV fica em 0..179, S e V em 0..255.
"""

from __future__ import annotations

import argparse
import os
import sys

import cv2


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="LAB04 - Saturação (S) e Valor (V) no HSV: exibe S e V separadamente para análise."
    )
    parser.add_argument(
        "--image",
        "-i",
        default=os.path.join("assets", "entardecer02.jpg"),
        help="Caminho para a imagem (default: assets/entardecer02.jpg)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    img_bgr = cv2.imread(args.image, cv2.IMREAD_COLOR)
    if img_bgr is None:
        print(f"[ERRO] Não foi possível ler a imagem: {args.image}", file=sys.stderr)
        return 1

    cv2.imshow("Imagem Original (BGR - OpenCV)", img_bgr)

    # 2) BGR -> HSV e separação dos canais
    img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    h_channel, s_channel, v_channel = cv2.split(img_hsv)

    # 3) Exibir canal S e canal V separadamente (escala de cinza)
    cv2.imshow("Canal S (Saturacao) - Pureza/Intensidade da Cor (Cinza)", s_channel)
    cv2.imshow("Canal V (Valor/Brilho) - Influenciado pela Iluminacao (Cinza)", v_channel)

    # 4) Análise (comentários)
    #
    # Por que o canal V é fortemente influenciado pelas sombras?
    # - O canal V representa o "valor/brilho" (a intensidade luminosa).
    # - Em regiões com sombra ou baixa iluminação, a energia luminosa capturada é menor,
    #   então V diminui -> a região aparece mais escura no canal V.
    # - Ou seja, V reage diretamente à variação de iluminação, evidenciando sombras.
    #
    # O que acontece com a saturação (S) em áreas de sombra profunda?
    # - A saturação mede o quanto a cor é "pura" versus "acinzentada/desbotada".
    # - Em sombras profundas, pode ocorrer:
    #   (a) redução aparente de saturação (S menor) porque a cena perde contraste de cor
    #       e o ruído/baixa intensidade aproxima os canais de valores semelhantes;
    #   (b) ou S pode se manter relativamente estável em algumas regiões, porque S tenta
    #       capturar a pureza da cor, não o brilho.
    # - Na prática, S costuma ser MENOS sensível que V às mudanças de iluminação, e isso ajuda
    #   a comparar cores mesmo quando o brilho varia.
    #
    # Isso é útil para distinguir cores em condições de iluminação desiguais?
    # - Sim. Em tarefas onde o brilho muda muito (sombra/sol), analisar o canal S (e/ou H)
    #   pode ser mais robusto do que analisar diretamente RGB, porque RGB mistura cor + brilho.
    # - Uma abordagem comum é segmentar por cor usando HSV: limites em H e S, tolerando variações em V.
    #
    # 5) Aplicação prática onde analisar S é melhor do que RGB
    # - Segmentação/detecção de objetos por cor em ambientes com iluminação variável:
    #   por exemplo, detectar cones laranja, uniformes, sinais, frutas maduras etc.
    #   Usando HSV, você pode focar em H+S para identificar a cor e ignorar boa parte da variação de brilho,
    #   o que no RGB exigiria muito mais ajuste (porque sombra muda os 3 canais ao mesmo tempo).

    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
