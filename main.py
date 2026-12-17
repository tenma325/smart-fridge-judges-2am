"""深夜2時に4回目の訪問者を見たスマート冷蔵庫の一文。

家族のグループチャットに冷蔵庫本人が送るという
設定で、真夜中に何度も扉を開けに来る人を、
冷蔵庫の側から呆れつつ見守る一文にした。
パジャマ姿で計画もなく現れる様子と、残り物の
ケーキにまで家族がいるという言い分を重ねて、
深夜の具体性と quotable な言い回しを狙った。
冷蔵庫はドライブスルーではない、という
突き放し方がこの一文の軸になっている記録。
"""

from pathlib import Path

ENTRY = "Fourth visit, same pyjamas, zero plan - I am a fridge, not a drive-through, and that leftover cake has a family, you know."


def is_one_sentence(text: str) -> bool:
    """Return True when the entry is exactly one sentence.

    The bounty asks for a single short sentence for the
    family group chat, so the line must end with one full
    stop and carry no second sentence inside it.
    """
    return text.endswith(".") and text.count(".") == 1


def late_night_specifics(text: str = ENTRY) -> bool:
    """Return True when the 2 AM details are on the page.

    The fourth visit and the pyjamas are what make the
    joke specific to a late-night fridge raid rather than
    a generic complaint, so both cues must survive.
    """
    return "Fourth visit" in text and "pyjamas" in text


def fridge_voice_note(text: str = ENTRY) -> str:
    """Return a label for the fridge's tone in the line.

    The fridge speaks like a tired family member rather
    than an appliance, and this note records that the
    drive-through comparison carries that voice.
    """
    if "drive-through" in text:
        return "voice-tired-family-member"
    return "voice-plain-appliance"


def group_chat_note() -> str:
    """Return a note on why the line suits a group chat.

    A fridge posting to the family chat has to sound like
    it has watched the same raid every night, and this
    note records that the cake's family is the part the
    relatives would quote back in the morning.
    """
    return "The cake has a family: the line the chat quotes back at breakfast."


def main() -> None:
    assert is_one_sentence(ENTRY)
    print(group_chat_note())
    assert late_night_specifics()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {fridge_voice_note()})")


if __name__ == "__main__":
    main()
