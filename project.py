import curses
import sys
from random import choice
from signal import SIGINT, signal

from .prompt_logic import SegmantScreen
from .query_api import get_query
from .segmant_api import get_segmant

segmant = ""


def int_kill(signum, frame):
    print("\nEducated Exit.")
    sys.exit(0)


def afterword():
    words = [
        "Wisdom is the lost property of the believer. — Prophet Muhammad",
        "Today a reader, tomorrow a leader. — Margaret Fuller",
        "A reader lives a thousand lives before he dies. — George R. R. Martin",
        "Books are a uniquely portable magic. — Stephen King",
        "Reading is to the mind what exercise is to the body. — Joseph Addison",
        "Once you learn to read, you will be forever free. — Frederick Douglass",
        "The more that you read, the more things you will know. — Dr. Seuss",
        "There is no friend as loyal as a book. — Ernest Hemingway",
        "A room without books is like a body without a soul. — Marcus Tullius Cicero",
        "Books are mirrors: you only see in them what you already have inside you. — Carlos Ruiz Zafón",
        "Reading gives us someplace to go when we have to stay where we are. — Mason Cooley",
        "Wear the old coat and buy the new book. — Austin Phelps",
        "A book is a gift you can open again and again. — Garrison Keillor",
        "Books wash away from the soul the dust of everyday life. — Berthold Auerbach",
        "The world belongs to those who read. — Rick Holland",
        "Reading brings us unknown friends. — Honoré de Balzac",
        "Books are the training weights of the mind. — Epictetus",
        "Reading is essential for those who seek to rise above the ordinary. — Jim Rohn",
        "Reading is an exercise in empathy. — Malorie Blackman",
        "Books open your mind, broaden your mind, and strengthen you as nothing else can. — William Feather",
        "Reading is a discount ticket to everywhere. — Mary Schmich",
        "Books are the plane, and the train, and the road. — Anna Quindlen",
        "Reading is a conversation. All books talk. But a good book listens as well. — Mark Haddon",
        "The reading of all good books is like conversation with the finest minds. — René Descartes",
        "Never trust anyone who has not brought a book with them. — Lemony Snicket",
        "So many books, so little time. — Frank Zappa",
        "Books may well be the only true magic. — Alice Hoffman",
        "A book is a dream that you hold in your hands. — Neil Gaiman",
        "The library is inhabited by spirits that come out of the pages at night. — Isabel Allende",
        "Books are lighthouses erected in the great sea of time. — E. P. Whipple",
        "Reading is to light a fire. — Victor Hugo",
        "Literature is the most agreeable way of ignoring life. — Fernando Pessoa",
        "Reading one book is like eating one potato chip. — Diane Duane",
        "Books let you travel without moving your feet. — Jhumpa Lahiri",
        "The man who does not read has no advantage over the man who cannot read. — Mark Twain",
        "Reading nourishes the soul. — Voltaire",
        "Books are a hard-bound drug with no danger of an overdose. — Isaac Asimov",
        "Reading is a basic tool in the living of a good life. — Mortimer J. Adler",
        "Books are humanity in print. — Barbara Tuchman",
    ]
    print("\033[2J\033[H", choice(words), "\n", sep="")


def fetch_data():
    global segmant
    print(get_query())
    segmant = get_segmant()


def prompt(stdscr):
    prompt = SegmantScreen(stdscr)
    prompt.target_text = segmant
    prompt.draw_static()
    prompt.draw_dynamic()


if __name__ == "__main__":
    signal(SIGINT, int_kill)
    fetch_data()
    curses.wrapper(prompt)
    afterword()
