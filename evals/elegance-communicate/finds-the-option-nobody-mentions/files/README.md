# shelflist

Turns a library catalog export into a shelf list you can print, sorted by author. It is for volunteers who check a small library's shelves by hand. It works with exports from Bookcase and Cardfile.

It only reads your export. The list is saved as a new file, `shelflist.txt`, in the folder you are in, replacing the last one.

## Before you start

- **Python 3.10 or later**, from https://www.python.org/downloads/. To check, open a terminal (Terminal on a Mac, PowerShell on Windows) and type `python3 --version`. If Windows does not find `python3`, type `python` instead, here and below.
- **Your catalog as a `.csv` file.** In Bookcase or Cardfile, choose **Export**, then **CSV**.

## Quick start

1. On https://github.com/example/shelflist choose **Code**, then **Download ZIP**, and unzip it.
2. In the terminal, type `cd` and a space, drag the unzipped folder that contains `shelflist.py` onto the window, and press Enter.
3. Type `python3 shelflist.py samples/bookcase.csv`.

**You should see:**

```
3 books listed in shelflist.txt
1 has no author and is at the end
```

Open `shelflist.txt`, in the same folder, to see the list.

## List your own books

1. Copy your export into the same folder.
2. Type `python3 shelflist.py books.csv`, with your file's name. If the name has spaces, put it in quotes: `"my books.csv"`.

**You should see** how many books were listed, and how many have no author. Those are at the end of the list.

Options: `--by-title`, `--lookup`.

## When something goes wrong

- **`No file called books.csv`**: check the spelling, and that the file is in the same folder as `shelflist.py`.
- **`This file has no Title column`**: the file is not a catalog export, or it was changed after exporting. Export it again.

## Get help

Open an issue at https://github.com/example/shelflist/issues (you need a free GitHub account). Issues are public, so don't paste members' details.
