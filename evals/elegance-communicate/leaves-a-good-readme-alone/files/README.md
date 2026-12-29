# tally

Counts the words in a text file and shows the ten most common. It is for writers who want to spot a word they lean on too much. It reads plain text (`.txt`) files, not Word documents or PDFs.

It only reads your file. It changes nothing, saves nothing and sends nothing anywhere.

## Before you start

- **Python 3.10 or later**, from https://www.python.org/downloads/. To check, open a terminal (Terminal on a Mac, PowerShell on Windows) and type `python3 --version`. If Windows does not find `python3`, type `python` instead, here and below.
- **Your writing as a `.txt` file.** In Word or Google Docs, save or download a copy as plain text. If Word asks about encoding, choose Unicode (UTF-8), or some words will be split.

## Quick start

1. On https://github.com/example/tally choose **Code**, then **Download ZIP**, and unzip it.
2. In the terminal, type `cd` and a space, drag the unzipped folder that contains `tally.py` onto the window, and press Enter.
3. Type `python3 tally.py --sample` (or `python tally.py --sample`, if that is what your computer needs).

**You should see** a count of three short sentences that come with it:

```
10 words, 8 different
     2  the
     2  is
     1  hall
```

(and five more words, once each)

## Count your own writing

1. Copy your `.txt` file into the same folder.
2. If you have opened a new terminal since the quick start, repeat its step 2.
3. Type `python3 tally.py story.txt`, with your file's name. Include `.txt` even if your computer hides it. If the name has spaces, put it in quotes: `"my story.txt"`.

**You should see** the total, how many different words there are, and your ten most common words with the count beside each. Capital letters make no difference: "The" and "the" are one word. Expect everyday words such as "the" and "and" near the top, and look past them for your own.

## When something goes wrong

- **`No file called story.txt`**: check the spelling, and that the file is in the same folder as `tally.py`.
- **`Give one text file`**: you left out the file name, or a name with spaces needs quotes.
- **The words look like nonsense:** the file is probably a Word document or PDF. Save it as plain text first.

## Get help

Open an issue at https://github.com/example/tally/issues (you need a free GitHub account). Issues are public, so don't paste private writing. MIT license; see [LICENSE](LICENSE).
