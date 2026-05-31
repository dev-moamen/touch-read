import curses
import shutil
import signal
import time


class SegmantScreen:
    def __init__(self, stdscr):
        self.COLUMNS, self.ROWS = shutil.get_terminal_size()

        curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_RED)
        curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_GREEN)
        curses.init_pair(3, curses.COLOR_BLACK, curses.COLOR_WHITE)
        self.INCORRECT_COLOR = curses.color_pair(1)
        self.CORRECT_COLOR = curses.color_pair(2)
        self.INSTRUCTIONS_COLOR = curses.color_pair(3)

        self.stdscr = stdscr
        self.pad = curses.newpad(1000, self.COLUMNS - 1)
        self.wpm_win = curses.newwin(1, 13, self.ROWS - 1, self.COLUMNS - 14)
        self.instructions_win = curses.newwin(1, 40, self.ROWS - 1, 0)
        self.options_win = curses.newwin(1, 30, self.ROWS - 1, self.COLUMNS // 3)

        self.target_text = ""
        self.input_text = list()

        self.top_row = 0
        self.pad_ref = (self.top_row, 0, 0, 0, self.ROWS - 2, self.COLUMNS - 1)

        self.keys_typed = 0
        self.time_elapsed = 0
        self.wpm = 0

        self.break_flag = 0
        signal.signal(signal.SIGINT, self.set_break)
        self.pad.nodelay(True)

    def draw_static(self, caseer=0):
        self.pad.erase()
        self.pad.addstr(self.target_text)
        self.pad.move(0, 0)
        self.stdscr.move(0, 0)
        self.instructions(caseer)
        self.refresh_all()

    def draw_dynamic(self):
        while True:
            key = self.pad.getch()
            if key != -1 or self.break_flag:
                break
        self.instructions(1)
        self.instructions(3)
        self.refresh_all()
        timer = time.time()

        index = 0
        while index < len(self.target_text) and not self.break_flag:
            self.pre_y, _ = self.pad.getyx()
            while True:
                try:
                    if self.break_flag:
                        break
                    key = self.pad.getkey()
                    break
                except curses.error:
                    pass
            if key not in ["\b", "\x7f"]:
                self.input_text.append(key)
                self.keys_typed += 1
                color = (
                    self.CORRECT_COLOR
                    if self.input_text[index] == self.target_text[index]
                    else self.INCORRECT_COLOR
                )
                self.pad.addstr(self.target_text[index], color)
                index += 1
            else:
                if (_ := self.pad.getyx()) != (0, 0):
                    self.scroll_up()
                    self.draw_static(1)
                    self.input_text.pop()
                    for j in range(len(self.input_text)):
                        if self.input_text[j] == self.target_text[j]:
                            self.pad.addstr(self.input_text[j], self.CORRECT_COLOR)
                        else:
                            self.pad.addstr(self.target_text[j], self.INCORRECT_COLOR)
                    index -= 1

            self.time_elapsed = time.time() - timer
            self.refresh_all()
        self.instructions(2)
        self.refresh_all()
        while True:
            key = self.pad.getch()
            if key != -1:
                break

    def wpm_metric(self):
        if self.time_elapsed:
            self.wpm = (self.keys_typed / 5) / (self.time_elapsed / 60)
        self.wpm_win.erase()
        self.wpm_win.addstr(0, 0, f"WPM: {int(self.wpm)}", self.INSTRUCTIONS_COLOR)

    def instructions(self, caseer):
        if caseer in [0, 1]:
            self.instructions_win.erase()
        elif caseer in [2]:
            self.instructions_win.erase()
            self.options_win.erase()
        elif caseer in [3]:
            self.options_win.erase()

        match caseer:
            case 0:
                self.instructions_win.addstr(
                    0, 0, "Press any key to start", self.INSTRUCTIONS_COLOR
                )
            case 1:
                self.instructions_win.addstr(
                    0, 0, "Fast reading!", self.INSTRUCTIONS_COLOR
                )
            case 2:
                self.instructions_win.addstr(
                    0, 0, "Press any key to exit", self.INSTRUCTIONS_COLOR
                )
            case 3:
                self.options_win.addstr(
                    0, 0, "Press 'CTRL+C' to exit", self.INSTRUCTIONS_COLOR
                )

    def scroll_logic(self):
        curr_y, curr_x = self.pad.getyx()
        if curr_y >= self.ROWS // 2 and curr_x == 0 and curr_y != self.pre_y:
            self.top_row += 1
            self.pad_ref = (self.top_row, 0, 0, 0, self.ROWS - 2, self.COLUMNS - 1)

    def scroll_up(self):
        if (_ := self.pad.getyx())[1] == 0 and self.top_row > 0:
            self.top_row -= 1
            self.pad_ref = (self.top_row, 0, 0, 0, self.ROWS - 2, self.COLUMNS - 1)

    def refresh_all(self):  # order is extremely important
        self.scroll_logic()
        self.wpm_metric()
        self.instructions_win.refresh()
        self.options_win.refresh()
        self.wpm_win.refresh()
        self.pad.refresh(*self.pad_ref)

    def set_break(self, signum, frame):
        self.break_flag = 1
        self.instructions(2)
        self.refresh_all()


def main(stdscr):
    screen = SegmantScreen(stdscr)
    screen.draw_static()
    screen.draw_dynamic()


if __name__ == "__main__":
    curses.wrapper(main)
