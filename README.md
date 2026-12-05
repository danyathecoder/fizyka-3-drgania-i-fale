# Fizyka III: testy z drgań i fal

Testy abcd do nauki przed kolokwium i egzaminem z Fizyki III (Drgania i fale, FUW).

**[Otwórz testy](https://danyathecoder.github.io/fizyka-3-drgania-i-fale/)**

- 120 pytań z wykładów 1–9, podzielonych na 12 testów po 10 pytań (30 minut, jak na kolokwium)
- po każdym teście wyjaśnienia i numer slajdu
- powtórka samych błędów i pytania z jednego wykładu

To nieoficjalne materiały do nauki i mogą zawierać błędy.

## Uwagi i nowe pytania

[Zgłoś błąd, zaproponuj pytanie albo napisz, co mogę poprawić](https://forms.gle/tgC5NgGafNDnKxSC9). Formularz jest anonimowy i nie wymaga logowania.

## Jak dodać pytanie w kodzie

Pytania są w katalogu `pytania/`, oddzielone pustą linią:

```
# L3 20 *
Treść pytania
+ poprawna odpowiedź
- błędna
- błędna
- błędna
! wyjaśnienie
```

`L3 20` to wykład 3, strona 20 w PDF. Gwiazdka oznacza pytanie do testów „Najważniejsze”. Wzory pisze się w LaTeX-u między znakami `$`, np. `$\omega = \sqrt{\omega_0^2 - \beta^2}$`.

Potem `npm install` i `python3 build.py` tworzą nowy `index.html`. Wzory renderuje [KaTeX](https://katex.org) przy budowaniu, a czcionki (KaTeX i Latin Modern) są wklejone w plik, więc strona nie pobiera nic z zewnątrz.
