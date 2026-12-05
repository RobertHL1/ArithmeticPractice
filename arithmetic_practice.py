import random
import time
import tkinter as tk
from abc import ABC, abstractmethod
from collections import deque
from dataclasses import dataclass
from enum import Enum
from tkinter import font as tkfont
from tkinter import ttk

# --------------------------------------------------------------------------
# Exercise logic
# --------------------------------------------------------------------------
# TODO: Add solution guides
# TODO: Make the app shareable


class ArithmeticExercise(Enum):
    BEGINNER_ADDITION = 1
    BASIC_SUBTRACTION_WITH_BORROWING = 2
    BEGINNER_SUBTRACTION = 3
    TIMES_TABLES = 4
    SQUARE_WITH_FIVE = 5
    MULT_BY_ELEVEN = 6
    SPECIAL_COMPLEMENT_MULT = 7
    RANDOM = 8
    # ONE_DIGIT_DIVISION = 0
    # INTERMEDIATE_ADDITION = 0
    # INTERMEDIATE_SUBTRACTION = 0
    # SQUARES = 0
    # TWO_BY_ONE_MULTIPLICATION = 0
    # THREE_BY_ONE_MULTIPLICATION = 0
    # TWO_DIGIT_DIVISION = 0
    # TWO_BY_TWO_MULTIPLICATION = 0


ONE_DIGIT_NUMBERS = list(range(2, 10))
TWO_DIGIT_NUMBERS = list(range(10, 100))
THREE_DIGIT_NUMBERS = list(range(100, 1000))
TIMES_TABLES = list(range(2, 11))  # TODO: Decide what the limit is
DIVIDEND_DIGIT_OPTIONS = (2, 3, 4)
DEFAULT_DIVIDEND_DIGITS = 2


@dataclass(frozen=True)
class Question:
    text: str
    answer: int


class ExerciseStrategy(ABC):
    @abstractmethod
    def generate_exercise(self, *args, **kwargs) -> Question:
        pass


class BeginnerAdditionStrategy(ExerciseStrategy):
    def generate_exercise(self, *args, **kwargs) -> Question:
        a, b = random.choices(TWO_DIGIT_NUMBERS, k=2)
        return Question(f"{a} + {b}", a + b)


# class IntermediateAdditionStrategy(ExerciseStrategy):
#     def generate_exercise(self, *args, **kwargs) -> Question:
#         a, b = random.choices(THREE_DIGIT_NUMBERS, k=2)
#         return Question(f"{a} + {b}", a + b)


class BeginnerSubtractionStrategy(ExerciseStrategy):
    def generate_exercise(self, *args, **kwargs) -> Question:
        a, b = random.choices(TWO_DIGIT_NUMBERS, k=2)
        return Question(f"{a} − {b}", a - b)


class BasicSubtractionWithBorrowingStrategy(ExerciseStrategy):
    def generate_exercise(self, *args, **kwargs) -> Question:
        tens_digit = random.choice(range(1, 10))
        units_digit_first = random.choice(range(9))
        first_number = int(f"{tens_digit}{units_digit_first}")
        second_number = random.choice(range(units_digit_first + 1, 10))
        return Question(
            f"{first_number} - {second_number}", first_number - second_number
        )


# class IntermediateSubtractionStrategy(ExerciseStrategy):
#     def generate_exercise(self, *args, **kwargs) -> Question:
#         a, b = random.choices(THREE_DIGIT_NUMBERS, k=2)
#         return Question(f"{a} − {b}", a - b)


class TimesTablesStrategy(ExerciseStrategy):
    def generate_exercise(self, *args, **kwargs) -> Question:
        a, b = random.choices(TIMES_TABLES, k=2)
        return Question(f"{a} × {b}", a * b)


# class TwoByOneMultiplicationStrategy(ExerciseStrategy):
#     def generate_exercise(self, *args, **kwargs) -> Question:
#         a = random.choice(TWO_DIGIT_NUMBERS)
#         b = random.choice(ONE_DIGIT_NUMBERS)
#         return Question(f"{a} × {b}", a * b)


# class ThreeByOneMultiplicationStrategy(ExerciseStrategy):
#     def generate_exercise(self, *args, **kwargs) -> Question:
#         a = random.choice(THREE_DIGIT_NUMBERS)
#         b = random.choice(ONE_DIGIT_NUMBERS)
#         return Question(f"{a} × {b}", a * b)


# class TwoByTwoMultiplicationStrategy(ExerciseStrategy):
#     def generate_exercise(self, *args, **kwargs) -> Question:
#         a = random.choice(TWO_DIGIT_NUMBERS)
#         b = random.choice(TWO_DIGIT_NUMBERS)
#         return Question(f"{a} × {b}", a * b)


# class SquaresStrategy(ExerciseStrategy):
#     def generate_exercise(self, *args, **kwargs) -> Question:
#         n = random.choice(list(range(1, 10)) + TWO_DIGIT_NUMBERS)
#         return Question(f"{n}²", n**2)
#


class ElevenMultStrategy(ExerciseStrategy):
    def generate_exercise(self, *args, **kwargs) -> Question:
        n = random.choice(range(10, 100))
        return Question(f"{n} x 11", n * 11)


class SquareWithFiveStrategy(ExerciseStrategy):
    def generate_exercise(self, *args, **kwargs) -> Question:
        n = random.choice(range(1, 10))
        return Question(f"{n}5²", int(str(n) + "5") ** 2)


class SpecialComplementMultStrategy(ExerciseStrategy):
    def generate_exercise(self, *args, **kwargs) -> Question:
        tens = random.choice(range(1, 10))
        units = random.choice(range(1, 10))
        n1 = int(str(tens) + str(units))
        n2 = int(str(tens) + str(10 - units))
        return Question(f"{n1} x {n2}", n1 * n2)


def division_question(divisor: int, dividend_digits: int) -> Question:
    min_dividend = 10 ** (dividend_digits - 1)
    max_dividend = 10**dividend_digits - 1
    min_quotient = (min_dividend + divisor - 1) // divisor
    max_quotient = max_dividend // divisor
    quotient = random.randint(min_quotient, max_quotient)
    return Question(f"{divisor * quotient} ÷ {divisor}", quotient)


class OneDigitDivisionStrategy(ExerciseStrategy):
    def generate_exercise(
        self, dividend_digits: int = DEFAULT_DIVIDEND_DIGITS, *args
    ) -> Question:
        return division_question(random.randint(2, 9), dividend_digits)


class TwoDigitDivisionStrategy(ExerciseStrategy):
    def generate_exercise(
        self, dividend_digits: int = DEFAULT_DIVIDEND_DIGITS, *args
    ) -> Question:
        return division_question(random.randint(11, 99), dividend_digits)


STRATEGY_MAP = {
    ArithmeticExercise.BEGINNER_ADDITION: BeginnerAdditionStrategy,
    # ArithmeticExercise.INTERMEDIATE_ADDITION: IntermediateAdditionStrategy,
    ArithmeticExercise.BEGINNER_SUBTRACTION: BeginnerSubtractionStrategy,
    # ArithmeticExercise.INTERMEDIATE_SUBTRACTION: IntermediateSubtractionStrategy,
    ArithmeticExercise.TIMES_TABLES: TimesTablesStrategy,
    # ArithmeticExercise.TWO_BY_ONE_MULTIPLICATION: TwoByOneMultiplicationStrategy,
    # ArithmeticExercise.THREE_BY_ONE_MULTIPLICATION: ThreeByOneMultiplicationStrategy,
    # ArithmeticExercise.TWO_BY_TWO_MULTIPLICATION: TwoByTwoMultiplicationStrategy,
    # ArithmeticExercise.SQUARES: SquaresStrategy,
    ArithmeticExercise.BASIC_SUBTRACTION_WITH_BORROWING: BasicSubtractionWithBorrowingStrategy,
    # ArithmeticExercise.ONE_DIGIT_DIVISION: OneDigitDivisionStrategy,
    # ArithmeticExercise.TWO_DIGIT_DIVISION: TwoDigitDivisionStrategy,
    ArithmeticExercise.SQUARE_WITH_FIVE: SquareWithFiveStrategy,
    ArithmeticExercise.MULT_BY_ELEVEN: ElevenMultStrategy,
    ArithmeticExercise.SPECIAL_COMPLEMENT_MULT: SpecialComplementMultStrategy,
}

DIVISION_EXERCISES = (
    # ArithmeticExercise.ONE_DIGIT_DIVISION,
    # ArithmeticExercise.TWO_DIGIT_DIVISION,
)

CONCRETE_EXERCISES = [e for e in ArithmeticExercise if e != ArithmeticExercise.RANDOM]


def get_strategy(choice: ArithmeticExercise) -> ExerciseStrategy:
    strategy_class = STRATEGY_MAP.get(choice)
    if strategy_class:
        return strategy_class()
    raise ValueError("Exercise not implemented yet")


def pretty_name(exercise: ArithmeticExercise) -> str:
    return exercise.name.replace("_", " ").title()


# --------------------------------------------------------------------------
# GUI configuration
# --------------------------------------------------------------------------

DURATION_PRESETS = [
    ("30 seconds", 30),
    ("1 minute", 60),
    ("2 minutes", 120),
    ("5 minutes", 300),
    ("10 minutes", 600),
    ("No time limit", 0),
]

CUSTOM_DURATION = -1

BASE_FONT_SIZE = 16
MIN_FONT_SIZE = 10
MAX_FONT_SIZE = 32

ERROR_COLOR = "#c0392b"
OK_COLOR = "#27ae60"
MUTED_COLOR = "#7f8c8d"

NORMAL_BORDER_COLOR = "#3498db"
EXPIRED_BORDER_COLOR = "#e74c3c"


class ArithmeticApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Arithmetic Practice")
        self.geometry("900x960")
        self.minsize(760, 700)

        self.base_size = BASE_FONT_SIZE
        self._init_fonts()
        self._apply_fonts()
        self._bind_zoom_keys()

        # Settings state
        self.mode_var = tk.IntVar(value=ArithmeticExercise.RANDOM.value)
        self.dividend_digits_var = tk.IntVar(value=DEFAULT_DIVIDEND_DIGITS)
        self.duration_var = tk.IntVar(value=120)
        self.custom_seconds_var = tk.IntVar(value=90)
        self.filter_vars = {e: tk.BooleanVar(value=True) for e in CONCRETE_EXERCISES}

        # Session state
        self.strategies: dict[ArithmeticExercise, ExerciseStrategy] = {}
        self.pool: list[ArithmeticExercise] = []
        self.current: Question | None = None
        self.recent_questions: deque[str] = deque(maxlen=10)
        self.correct = 0
        self.incorrect = 0
        self.dividend_digits = DEFAULT_DIVIDEND_DIGITS
        self.duration = 0
        self.start_time = 0.0
        self.timer_job = None
        self.session_active = False
        self.time_expired = False

        self._build_setup_frame()
        self._build_game_frame()
        self._build_results_frame()
        focus_check = self.register(self._screen_takefocus)
        for frame in (self.setup_frame, self.game_frame, self.results_frame):
            frame.place(relwidth=1, relheight=1)
            self._limit_screen_focus(frame, f"{focus_check} {frame}")
        self.bind("<Return>", self._start_from_setup)
        self.bind("<KP_Enter>", self._start_from_setup)
        for key in ("p", "P", "m", "M", "e", "E"):
            self.bind(f"<KeyPress-{key}>", self._on_session_shortcut)
        self.show_setup()

    # ----------------------------------------------------------------------
    # Fonts
    # ----------------------------------------------------------------------

    def _init_fonts(self):
        self.f_title = tkfont.Font(weight="bold")
        self.f_status = tkfont.Font(weight="bold")
        self.f_category = tkfont.Font()
        self.f_question = tkfont.Font(weight="bold")
        self.f_entry = tkfont.Font()
        self.f_feedback = tkfont.Font()
        self.f_hint = tkfont.Font()
        self.f_results_title = tkfont.Font(weight="bold")
        self.f_results_big = tkfont.Font(weight="bold")
        self.f_results_detail = tkfont.Font()

    def _apply_fonts(self):
        s = self.base_size

        for name in (
            "TkDefaultFont",
            "TkTextFont",
            "TkMenuFont",
            "TkHeadingFont",
        ):
            tkfont.nametofont(name).configure(size=s)

        self.f_title.configure(size=s + 10)
        self.f_status.configure(size=s + 6)
        self.f_category.configure(size=s)
        self.f_question.configure(size=s * 4)
        self.f_entry.configure(size=int(s * 2.4))
        self.f_feedback.configure(size=s + 2)
        self.f_hint.configure(size=max(s - 2, 9))
        self.f_results_title.configure(size=s + 12)
        self.f_results_big.configure(size=s * 3)
        self.f_results_detail.configure(size=s + 4)

        style = ttk.Style(self)
        style.configure("TButton", padding=(s, s // 2))
        style.configure("TRadiobutton", padding=max(s // 4, 2))
        style.configure("TCheckbutton", padding=max(s // 4, 2))
        style.configure("TLabelframe", padding=s // 2)

    def _change_font_size(self, delta: int):
        new_size = max(
            MIN_FONT_SIZE,
            min(MAX_FONT_SIZE, self.base_size + delta),
        )

        if new_size != self.base_size:
            self.base_size = new_size
            self._apply_fonts()

    def _bind_zoom_keys(self):
        for seq in (
            "<Control-plus>",
            "<Control-equal>",
            "<Control-KP_Add>",
            "<Command-equal>",
        ):
            try:
                self.bind(seq, lambda _e: self._change_font_size(2))
            except tk.TclError:
                pass

        for seq in (
            "<Control-minus>",
            "<Control-KP_Subtract>",
            "<Command-minus>",
        ):
            try:
                self.bind(seq, lambda _e: self._change_font_size(-2))
            except tk.TclError:
                pass

    # ----------------------------------------------------------------------
    # Setup screen
    # ----------------------------------------------------------------------

    def _build_setup_frame(self):
        self.setup_frame = ttk.Frame(self, padding=20)

        header = ttk.Frame(self.setup_frame)
        header.pack(fill="x")

        ttk.Label(
            header,
            text="Arithmetic Practice",
            font=self.f_title,
        ).pack(side="left")

        ttk.Button(
            header,
            text="Start",
            command=self.start_session,
        ).pack(side="left", padx=(16, 0))

        self.setup_error = ttk.Label(
            self.setup_frame,
            text="",
            foreground=ERROR_COLOR,
        )
        self.setup_error.pack(anchor="w")

        # ttk.Label(
        #     self.setup_frame,
        #     text="Tip: press Ctrl and + or − to change the text size.",
        #     font=self.f_hint,
        #     foreground=MUTED_COLOR,
        # ).pack(anchor="w")

        ex_box = ttk.LabelFrame(
            self.setup_frame,
            text="Exercise",
        )
        ex_box.pack(fill="x", pady=(14, 0))

        for i, e in enumerate(ArithmeticExercise):
            ttk.Radiobutton(
                ex_box,
                text=pretty_name(e),
                value=e.value,
                variable=self.mode_var,
                command=self._update_filter_state,
            ).grid(
                row=i // 2,
                column=i % 2,
                sticky="w",
                padx=(0, 24),
            )

        ex_box.columnconfigure(0, weight=1)
        ex_box.columnconfigure(1, weight=1)

        dividend_row = ttk.Frame(ex_box)
        dividend_row.grid(
            row=(len(ArithmeticExercise) + 1) // 2,
            column=0,
            columnspan=2,
            sticky="w",
            pady=(8, 0),
        )
        ttk.Label(dividend_row, text="Dividend digits").pack(side="left")
        self.dividend_digits_select = ttk.Combobox(
            dividend_row,
            textvariable=self.dividend_digits_var,
            values=DIVIDEND_DIGIT_OPTIONS,
            width=4,
            state="readonly",
        )
        self.dividend_digits_select.pack(side="left", padx=(8, 0))

        self.filter_box = ttk.LabelFrame(
            self.setup_frame,
            text="Random mode: include these exercises",
        )
        self.filter_box.pack(fill="x", pady=(14, 0))

        self.filter_checks = []
        grid = ttk.Frame(self.filter_box)
        grid.pack(fill="x")
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        for i, e in enumerate(CONCRETE_EXERCISES):
            cb = ttk.Checkbutton(
                grid,
                text=pretty_name(e),
                variable=self.filter_vars[e],
                command=self._update_filter_state,
            )
            cb.grid(
                row=i // 2,
                column=i % 2,
                sticky="w",
                padx=(0, 24),
            )
            self.filter_checks.append(cb)

        btn_row = ttk.Frame(self.filter_box)
        btn_row.pack(anchor="w", pady=(8, 0))

        self.select_all_btn = ttk.Button(
            btn_row,
            text="Select all",
            command=lambda: self._set_all_filters(True),
        )
        self.select_all_btn.pack(side="left")

        self.select_none_btn = ttk.Button(
            btn_row,
            text="Select none",
            command=lambda: self._set_all_filters(False),
        )
        self.select_none_btn.pack(side="left", padx=(8, 0))

        dur_box = ttk.LabelFrame(
            self.setup_frame,
            text="Duration",
        )
        dur_box.pack(fill="x", pady=(14, 0))

        grid = ttk.Frame(dur_box)
        grid.pack(fill="x")

        for c in range(3):
            grid.columnconfigure(c, weight=1)

        for i, (label, secs) in enumerate(DURATION_PRESETS):
            ttk.Radiobutton(
                grid,
                text=label,
                value=secs,
                variable=self.duration_var,
            ).grid(
                row=i // 3,
                column=i % 3,
                sticky="w",
                padx=(0, 24),
            )

        custom_row = ttk.Frame(dur_box)
        custom_row.pack(anchor="w", pady=(8, 0))

        ttk.Radiobutton(
            custom_row,
            text="Custom (seconds):",
            value=CUSTOM_DURATION,
            variable=self.duration_var,
        ).pack(side="left")

        ttk.Spinbox(
            custom_row,
            from_=5,
            to=3600,
            increment=5,
            width=6,
            textvariable=self.custom_seconds_var,
        ).pack(side="left", padx=(8, 0))

        self._update_filter_state()

    def _set_all_filters(self, value: bool):
        for var in self.filter_vars.values():
            var.set(value)
        self._update_filter_state()

    def _update_filter_state(self):
        mode = ArithmeticExercise(self.mode_var.get())
        is_random = mode == ArithmeticExercise.RANDOM
        state = "normal" if is_random else "disabled"

        for w in (
            *self.filter_checks,
            self.select_all_btn,
            self.select_none_btn,
        ):
            w.configure(state=state)

        has_division = mode in DIVISION_EXERCISES or (
            is_random and any(self.filter_vars[e].get() for e in DIVISION_EXERCISES)
        )
        self.dividend_digits_select.configure(
            state="readonly" if has_division else "disabled"
        )

    # ----------------------------------------------------------------------
    # Game screen
    # ----------------------------------------------------------------------

    def _build_game_frame(self):
        # Outer frame provides the colored border.
        self.game_frame = tk.Frame(
            self,
            highlightthickness=5,
            highlightbackground=NORMAL_BORDER_COLOR,
            highlightcolor=NORMAL_BORDER_COLOR,
        )

        # All game widgets are placed inside the bordered frame.
        self.game_content = ttk.Frame(
            self.game_frame,
            padding=20,
        )
        self.game_content.pack(fill="both", expand=True)

        top = ttk.Frame(self.game_content)
        top.pack(fill="x")

        self.timer_label = ttk.Label(
            top,
            text="",
            font=self.f_status,
        )
        self.timer_label.pack(side="left")

        self.score_label = ttk.Label(
            top,
            text="Score: 0",
            font=self.f_status,
        )
        self.score_label.pack(side="right")

        center = ttk.Frame(self.game_content)
        center.pack(expand=True)

        self.category_label = ttk.Label(
            center,
            text="",
            font=self.f_category,
            foreground=MUTED_COLOR,
        )
        self.category_label.pack()

        self.question_label = ttk.Label(
            center,
            text="",
            font=self.f_question,
        )
        self.question_label.pack(pady=(10, 24))

        self.answer_entry = ttk.Entry(
            center,
            font=self.f_entry,
            justify="center",
            width=8,
        )
        self.answer_entry.pack()
        self.answer_entry.bind(
            "<KeyRelease>",
            self._on_key_release,
        )
        self.answer_entry.bind(
            "<Return>",
            self._on_submit,
        )
        # Handle shortcuts before the entry inserts the typed letter.
        for key in ("m", "M", "e", "E"):
            self.answer_entry.bind(f"<KeyPress-{key}>", self._on_session_shortcut)

        self.feedback_label = ttk.Label(
            center,
            text="",
            font=self.f_feedback,
        )
        self.feedback_label.pack(pady=(18, 0))

        ttk.Label(
            center,
            text=(
                "Correct answers advance automatically.\n"
                "Press Enter to submit a wrong answer or skip."
            ),
            font=self.f_hint,
            foreground=MUTED_COLOR,
            justify="center",
        ).pack(pady=(30, 0))

        bottom = ttk.Frame(self.game_content)
        bottom.pack(side="bottom", fill="x")

        ttk.Button(
            bottom,
            text="End session (E)",
            command=self.finish_session,
        ).pack(side="left")

        ttk.Button(
            bottom,
            text="Menu (M)",
            command=self.abort_to_menu,
        ).pack(side="right")

    # ----------------------------------------------------------------------
    # Results screen
    # ----------------------------------------------------------------------

    def _build_results_frame(self):
        self.results_frame = ttk.Frame(
            self,
            padding=20,
        )

        center = ttk.Frame(self.results_frame)
        center.pack(expand=True, fill="x")

        self.results_title = ttk.Label(
            center,
            text="Time's up!",
            font=self.f_results_title,
        )
        self.results_title.pack(pady=(0, 12))

        self.result_big = ttk.Label(
            center,
            text="",
            font=self.f_results_big,
        )
        self.result_big.pack()

        self.result_detail = ttk.Label(
            center,
            text="",
            font=self.f_results_detail,
            justify="center",
        )
        self.result_detail.pack(pady=(20, 36))

        ttk.Button(
            center,
            text="Play again (P)",
            command=self.start_session,
        ).pack(fill="x")

        ttk.Button(
            center,
            text="Back to menu (M)",
            command=self.show_setup,
        ).pack(fill="x", pady=(10, 0))

    def _on_session_shortcut(self, event):
        if self.active_frame is self.game_frame:
            actions = {"m": self.abort_to_menu, "e": self.finish_session}
        elif self.active_frame is self.results_frame:
            actions = {"p": self.start_session, "m": self.show_setup}
        else:
            return

        action = actions.get(event.keysym.lower())
        if action is not None:
            action()
            return "break"

    # ----------------------------------------------------------------------
    # Screen switching
    # ----------------------------------------------------------------------

    def _limit_screen_focus(self, widget, focus_check):
        for child in widget.winfo_children():
            if child.cget("takefocus") == "ttk::takefocus":
                child.configure(takefocus=focus_check)
            self._limit_screen_focus(child, focus_check)

    def _screen_takefocus(self, frame_path, widget_path):
        return frame_path == str(self.active_frame) and self.tk.getboolean(
            self.tk.call("ttk::takefocus", widget_path)
        )

    def _show(self, frame: ttk.Frame | tk.Frame):
        self.active_frame = frame
        frame.tkraise()

    def show_setup(self):
        self._cancel_timer()
        self.session_active = False
        self.time_expired = False
        self.setup_error.config(text="")
        self.unbind("<Escape>")
        self._show(self.setup_frame)
        self.focus_set()

    def _start_from_setup(self, _event):
        if self.active_frame is self.setup_frame:
            self.start_session()
            return "break"

    # ----------------------------------------------------------------------
    # Session control
    # ----------------------------------------------------------------------

    def start_session(self):
        mode = ArithmeticExercise(self.mode_var.get())

        if mode == ArithmeticExercise.RANDOM:
            self.pool = [e for e in CONCRETE_EXERCISES if self.filter_vars[e].get()]

            if not self.pool:
                self.setup_error.config(
                    text="Select at least one exercise for random mode."
                )
                self._show(self.setup_frame)
                return
        else:
            self.pool = [mode]

        duration = self.duration_var.get()

        if duration == CUSTOM_DURATION:
            try:
                duration = int(self.custom_seconds_var.get())
            except (tk.TclError, ValueError):
                duration = 0

            if duration <= 0:
                self.setup_error.config(
                    text="Enter a valid custom duration in seconds."
                )
                self._show(self.setup_frame)
                return

        self.dividend_digits = self.dividend_digits_var.get()
        self.duration = duration

        self.strategies = {e: get_strategy(e) for e in self.pool}

        self.correct = 0
        self.incorrect = 0
        self.session_active = True
        self.time_expired = False

        self.start_time = time.monotonic()

        self._cancel_timer()
        self.game_frame.config(
            highlightbackground=NORMAL_BORDER_COLOR,
            highlightcolor=NORMAL_BORDER_COLOR,
        )

        self._update_score()
        self.feedback_label.config(text="")

        self._show(self.game_frame)
        self.bind(
            "<Escape>",
            lambda _e: self.abort_to_menu(),
        )

        self._next_question()
        self._tick()

    def abort_to_menu(self):
        self.show_setup()

    def finish_session(self):
        if not self.session_active:
            return

        elapsed = time.monotonic() - self.start_time
        timed_out = self.duration > 0 and elapsed >= self.duration

        self.session_active = False
        self._cancel_timer()
        self.unbind("<Escape>")

        total = self.correct + self.incorrect
        accuracy = self.correct / total * 100 if total else 0

        minutes = max(elapsed, 1) / 60

        self.results_title.config(text="Time's up!" if timed_out else "Session ended")
        self.result_big.config(text=f"{self.correct} correct")
        self.result_detail.config(
            text=(
                f"Incorrect / skipped: {self.incorrect}\n"
                f"Accuracy: {accuracy:.0f}%\n"
                f"Pace: {self.correct / minutes:.1f} correct per minute"
            )
        )

        self._show(self.results_frame)
        self.focus_set()

    # ----------------------------------------------------------------------
    # Questions
    # ----------------------------------------------------------------------

    def _next_question(self):
        exercise = random.choice(self.pool)
        strategy = self.strategies[exercise]

        while True:
            question = strategy.generate_exercise(self.dividend_digits)
            if question.text not in self.recent_questions:
                break

        self.current = question
        self.question_label.config(text=self.current.text)
        self.recent_questions.append(question.text)

        self.category_label.config(
            text=pretty_name(exercise) if len(self.pool) > 1 else " "
        )

        self.answer_entry.delete(0, tk.END)
        self.answer_entry.focus_set()

    def _parse_answer(self):
        text = self.answer_entry.get().strip()

        try:
            return int(text)
        except ValueError:
            return None

    def _on_key_release(self, _event):
        if not self.session_active or self.current is None:
            return

        # Check the actual elapsed time in case the timer callback
        # has not yet run.
        if not self.time_expired:
            self._check_time_expired()

        if not self.session_active:
            return

        value = self._parse_answer()

        if value is not None and value == self.current.answer:
            self.correct += 1
            self._update_score()
            self.feedback_label.config(
                text="Correct!",
                foreground=OK_COLOR,
            )

            if self.time_expired:
                self.finish_session()
            else:
                self._next_question()

    def _on_submit(self, _event):
        if not self.session_active or self.current is None:
            return

        if not self.time_expired:
            self._check_time_expired()

        if not self.session_active:
            return

        value = self._parse_answer()

        # Correct answer.
        if value is not None and value == self.current.answer:
            self.correct += 1
            self._update_score()

            if self.time_expired:
                self.finish_session()
            else:
                self._next_question()

            return

        # Time has expired. Enter ends the session even if the
        # answer box is empty or contains an incorrect answer.
        if self.time_expired:
            self.incorrect += 1

            self.feedback_label.config(
                text=(f"Incorrect. {self.current.text} = {self.current.answer}"),
                foreground=ERROR_COLOR,
            )

            self.finish_session()
            return

        # Normal session: empty Enter does nothing.
        if self.answer_entry.get().strip() == "":
            return

        if value is None:
            self.feedback_label.config(
                text="Please enter a valid number.",
                foreground=ERROR_COLOR,
            )
            return

        # Normal session: incorrect answer.
        self.incorrect += 1

        self.feedback_label.config(
            text=(f"Incorrect. {self.current.text} = {self.current.answer}"),
            foreground=ERROR_COLOR,
        )

        self._next_question()

    def _update_score(self):
        self.score_label.config(text=f"Score: {self.correct}")

    # ----------------------------------------------------------------------
    # Timer
    # ----------------------------------------------------------------------

    def _check_time_expired(self):
        if (
            self.duration > 0
            and time.monotonic() - self.start_time >= self.duration
            and not self.time_expired
        ):
            self._cancel_timer()
            self._mark_time_expired()

        return self.time_expired

    def _mark_time_expired(self):
        if self.time_expired:
            return

        self.time_expired = True

        self.timer_label.config(text="Time: 0:00")

        # Change the game screen border to red.
        self.game_frame.config(
            highlightbackground=EXPIRED_BORDER_COLOR,
            highlightcolor=EXPIRED_BORDER_COLOR,
        )

        self.feedback_label.config(
            text="Time's up! Finish this question.",
            foreground=ERROR_COLOR,
        )

        # If the correct answer is already in the box,
        # count it and show the results immediately.
        if self.current is not None and self._parse_answer() == self.current.answer:
            self.correct += 1
            self._update_score()
            self.finish_session()

    def _tick(self):
        if not self.session_active:
            return

        elapsed = time.monotonic() - self.start_time

        if self.duration > 0:
            remaining = self.duration - elapsed

            if remaining <= 0:
                self.timer_job = None
                self._mark_time_expired()
                return

            secs = int(remaining + 0.999)

            self.timer_label.config(text=f"Time: {secs // 60}:{secs % 60:02d}")

        else:
            secs = int(elapsed)

            self.timer_label.config(text=f"Elapsed: {secs // 60}:{secs % 60:02d}")

        self.timer_job = self.after(100, self._tick)

    def _cancel_timer(self):
        if self.timer_job is not None:
            self.after_cancel(self.timer_job)
            self.timer_job = None


if __name__ == "__main__":
    ArithmeticApp().mainloop()
