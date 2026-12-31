class Question:
    """Сұрақ класы."""
    def __init__(self, text, answer, points):
        if not text:
            raise ValueError("text бос")
        self._text = text
        self._answer = answer
        self._points = points

    def __str__(self):
        return f"{self._text} ({self._points} ұпай)"

    def check(self, answer):
        return self._points if answer == self._answer else 0
