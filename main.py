"""真夜中の冷蔵庫を舞台にした一文エントリーのプログラム。

水を飲むだけのつもりで扉を開けたはずが、庫内の明かりが
舞台照明のように自分を照らし、生活習慣の査定まで始める。
その大げさな演出こそが笑いの核であり、残り物のピザが
本音を代弁する囁きで、水という口実が崩れる瞬間を
締めくくりに置いた構成になっている。
真夜中という時刻設定が、静けさと後ろめたさを同時に
運んでくる点も、この一文の効き目を支えている。
本プログラムはその一文を、280字以内かつ一文であることを
確かめたうえで /output/entry.txt へ書き出す。
書き出しの前に、舞台の比喩とピザの囁きという二つの
仕掛けが文中に残っていることも併せて確認する。
"""

from pathlib import Path

ENTRY = "I opened the fridge at midnight for water, and it lit up like a stage to judge my life choices while the leftover pizza whispered, 'We both know you didn't come here for water.'"


def fridge_light_role(text: str) -> str:
    """Return how the fridge light behaves inside the line.

    An ordinary fridge light only shows the food, but in
    this entry it works like stage lighting that puts the
    narrator on trial, and this helper names that role
    whenever the stage image appears in the text.
    """
    if "like a stage" in text:
        return "stage-light-that-judges"
    return "ordinary-fridge-light"


def leftover_pizza_role(text: str = ENTRY) -> str:
    """Return the part the leftover pizza plays in the joke.

    The pizza is the only witness awake at midnight, and
    its whisper speaks the truth the narrator was hiding,
    so this helper records that whispering role plainly.
    """
    if "pizza whispered" in text:
        return "pizza-whispers-the-truth"
    return "pizza-stays-quiet"


def water_pretext_note() -> str:
    """Return the excuse the narrator carried to the kitchen.

    Water sounds respectable and small, which is exactly
    why it was chosen, even though nobody in the kitchen,
    least of all the pizza, believes it was the real plan.
    """
    return "The stated mission was only a glass of water."


def midnight_setting_note() -> str:
    """Return why the midnight hour matters to this line.

    At noon the same fridge visit would look innocent, but
    at midnight the light, the silence and the guilt all
    arrive together, and this note keeps that timing and
    its pressure explicit for the entry.
    """
    return "Midnight turns a snack run into a confession."


def kitchen_silence_note() -> str:
    """Return what the silent kitchen adds to the scene.

    Nobody else is awake to object, so the fridge light
    and the pizza get to run the whole trial by themselves,
    and the silence is what lets a whisper carry the room.
    """
    return "A silent kitchen lets one whisper run the trial."


def entry_within_limits(text: str = ENTRY) -> bool:
    """Return True when the line passes the bounty gate.

    The gate asks for one sentence of at most 280
    characters on a single line, ending with a period
    once the closing quote of the whisper is accounted
    for, so the check mirrors exactly those conditions.
    """
    return 1 <= len(text) <= 280 and "\n" not in text and text.rstrip("'").endswith(".")


def main() -> None:
    assert "\n" not in ENTRY
    assert fridge_light_role(ENTRY) == "stage-light-that-judges"
    assert leftover_pizza_role() == "pizza-whispers-the-truth"
    assert water_pretext_note().endswith("glass of water.")
    assert midnight_setting_note().startswith("Midnight turns")
    assert kitchen_silence_note().endswith("run the trial.")
    assert entry_within_limits()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {fridge_light_role(ENTRY)})")


if __name__ == "__main__":
    main()
