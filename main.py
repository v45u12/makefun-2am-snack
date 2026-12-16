"""Entry for make.fun: the 2 AM three-ingredient snack."""
import os

LINE = """Crispy Chili-Cheese Dumplings (2 A.M. edition)
Ingredients: 8 frozen dumplings, a handful of shredded cheese, 2 tsp chili crisp.
1. Heat a nonstick pan on medium-high; add dumplings flat-side down with a splash of water.
2. Cover and steam 5 minutes, then uncover and fry 2-3 minutes until bottoms are deep golden and crisp.
3. Scatter cheese over the top, cover 1 minute to melt into lacy edges.
4. Slide onto a plate, spoon chili crisp over everything, and eat straight from the pan if nobody's watching."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
