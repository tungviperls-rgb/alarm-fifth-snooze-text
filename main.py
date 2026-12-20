"""Print the alarm clock's one-line text after the fifth snooze."""


TEXT = "Snooze #5 at 7:42: I texted your boss 'OMW' — on my mattress, waiting."


def main() -> None:
    assert "\n" not in TEXT and len(TEXT) < 140 and len(TEXT.encode()) < 140
    print(TEXT)


if __name__ == "__main__":
    main()
