"""Synthetic screen comparisons. Run with python3 test_views.py -v."""

import unittest

# Labels are local to the example. Each item represents one visible chat bubble.
QUESTION = ("Mia", "Where's the replay?")
CHAT = ("Sam", "See you Thursday!")
REPLY = ("AsideBot", "Open the calendar and tap Replay.")
GROUP = [QUESTION, CHAT]
MIA = [QUESTION, REPLY, CHAT]
SAM = [QUESTION, CHAT]


def check_views(public, screens, answers):
    """Compare two snapshots with a hand-labeled transcript.

    The keys in answers are positions in the public transcript, starting at 0.
    We assume a quiet moment after delivery, before any follow-up taps.
    """
    if set(screens) != {"Mia", "Sam"}:
        raise AssertionError("This example needs both member screens")
    if set(answers) - set(range(len(public))):
        raise ValueError("Answer refers to a missing question")

    for viewer, actual in screens.items():
        expected = []
        for position, bubble in enumerate(public):
            author, _ = bubble
            expected.append(bubble)
            if author == viewer and position in answers:
                expected.append(answers[position])
        if actual != expected:
            raise AssertionError(f"{viewer} saw a different sequence of bubbles")


class MemberViews(unittest.TestCase):
    def test_only_the_asker_sees_the_answer(self):
        check_views(GROUP, {"Mia": MIA, "Sam": SAM}, {0: REPLY})

    def test_a_public_copy_fails_even_when_the_asker_view_is_correct(self):
        with self.assertRaisesRegex(AssertionError, "Sam"):
            check_views(GROUP, {"Mia": MIA, "Sam": MIA}, {0: REPLY})

    def test_an_extra_copy_on_the_right_screen_also_fails(self):
        duplicate = [QUESTION, REPLY, REPLY, CHAT]
        with self.assertRaisesRegex(AssertionError, "Mia"):
            check_views(GROUP, {"Mia": duplicate, "Sam": SAM}, {0: REPLY})

    def test_the_next_group_message_must_remain_visible(self):
        with self.assertRaisesRegex(AssertionError, "Sam"):
            check_views(GROUP, {"Mia": MIA, "Sam": [QUESTION]}, {0: REPLY})

    def test_a_missing_answer_is_a_failure(self):
        with self.assertRaisesRegex(AssertionError, "Mia"):
            check_views(GROUP, {"Mia": GROUP, "Sam": SAM}, {0: REPLY})

    def test_the_same_words_can_come_from_two_different_people(self):
        second = ("Sam", "Where's the replay?")
        both = [QUESTION, second]
        correct = {"Mia": [QUESTION, REPLY, second], "Sam": [QUESTION, second, REPLY]}
        check_views(both, correct, {0: REPLY, 1: REPLY})
        wrong_place = dict(correct, Sam=correct["Mia"])
        with self.assertRaisesRegex(AssertionError, "Sam"):
            check_views(both, wrong_place, {0: REPLY, 1: REPLY})

    def test_chat_and_an_unanswered_question_stay_quiet(self):
        quiet = [CHAT, ("Mia", "Has the venue changed?")]
        check_views(quiet, {"Mia": quiet, "Sam": quiet}, {})
        guess = quiet + [("AsideBot", "Yes, try the park.")]
        with self.assertRaisesRegex(AssertionError, "Mia"):
            check_views(quiet, {"Mia": guess, "Sam": quiet}, {})

    def test_an_answer_needs_a_real_message(self):
        with self.assertRaisesRegex(ValueError, "missing question"):
            check_views(GROUP, {"Mia": MIA, "Sam": SAM}, {9: REPLY})

    def test_a_single_screenshot_cannot_establish_privacy(self):
        with self.assertRaisesRegex(AssertionError, "screens"):
            check_views(GROUP, {"Mia": MIA}, {0: REPLY})


if __name__ == "__main__":
    unittest.main()
