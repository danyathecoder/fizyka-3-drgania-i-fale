# Fizyka III: testy z drgań i fal

Testy abcd do nauki przed kolokwium i egzaminem z Fizyki III (Drgania i fale, FUW).

**[Otwórz testy](https://danyathecoder.github.io/fizyka-3-drgania-i-fale/)**

- 120 pytań z wykładów 1–9, podzielonych na 12 testów po 10 pytań (30 minut, jak na kolokwium)
- po każdym teście wyjaśnienia i numer slajdu
- powtórka samych błędów i pytania z jednego wykładu

To nieoficjalne materiały do nauki i mogą zawierać błędy.

## Uwagi i nowe pytania

- [Co mogę poprawić?](https://github.com/danyathecoder/fizyka-3-drgania-i-fale/issues/new?template=uwaga.yml)
- [Zaproponuj pytanie](https://github.com/danyathecoder/fizyka-3-drgania-i-fale/issues/new?template=nowe-pytanie.yml)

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

`L3 20` to wykład 3, strona 20 w PDF. Gwiazdka oznacza pytanie do testów „Najważniejsze”. Indeksy zapisuje się jako `x_0` lub `x_{max}`, potęgi jako `e^{−βt}`, ułamek jako `\f{a}{b}`, pierwiastek jako `\s{x}`.

Potem `python3 build.py` tworzy nowy `index.html`.
