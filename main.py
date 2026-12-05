import os

POEM = """Drafts

At 2 a.m. the screen is the only light left in the room,
and my thumb hovers over words I have typed a hundred times.
I miss you — backspaced letter by letter till the box is empty,
till the cursor blinks alone, a small pulse in the dark.

All year the draft has lived here, folded tight as a paper boat
I never set down on the water, an apology pressed flat
between the glass and the battery of my phone,
still warm where my hand held it too long.

Tomorrow, I tell myself. Tomorrow the sentence will be braver,
the hour less lonely. But tomorrow brings its own weather,
and the message stays — unsent, unfinished, mine.

So here it is at last, in ink instead of light:
I miss you. I never stopped. I only ever stopped typing.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(POEM)

if __name__ == "__main__":
    main()
