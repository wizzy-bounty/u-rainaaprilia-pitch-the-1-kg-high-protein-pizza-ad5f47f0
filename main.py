import os

ENTRY_TEXT = "Make the kilo earn its protein: mix 260g bread flour, 150g Greek yogurt, 50g water, 5g yeast, 5g salt and 10g olive oil; rest 30 minutes, stretch on a tray, spread 120g tomato sauce, then load 190g mozzarella, 190g cooked chicken breast and 20g Parmesan. Bake at your oven's hottest for 12-14 minutes until the crust blisters and the cheese pulls. A true 1,000g pizza, about 160g protein (40g a quarter), still crisp, juicy, unmistakably pizza."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
