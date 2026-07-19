import unittest


class CourseJourney:
    """Deterministic contract model for the documented conversation state machine."""

    def __init__(self):
        self.status = "NOT_STARTED"
        self.current_stage = None
        self.current_question = "opening"
        self.completed_stages = []
        self.skipped_stages = []
        self.revealed_questions = []
        self.weak_points = []
        self.paused = False
        self.hint_level = 0
        self.visited_stages = []

    def start(self, explicit=True):
        if not explicit:
            return False
        self.status = "STAGE_ACTIVE"
        self.current_stage = 0
        self.visited_stages.append(0)
        return True

    def needs_help(self, reason="unknown"):
        self.hint_level += 1
        if reason == "timeout":
            self.weak_points.append((self.current_stage, self.current_question))
        return "hint_1" if self.hint_level == 1 else "hint_2"

    def skip_question(self):
        marker = (self.current_stage, self.current_question)
        self.revealed_questions.append(marker)
        self.hint_level = 0
        return "reveal"

    def complete_stage(self):
        self.completed_stages.append(self.current_stage)
        self._advance()

    def skip_stage(self):
        self.skipped_stages.append(self.current_stage)
        self._advance()

    def _advance(self):
        self.hint_level = 0
        if self.current_stage == 9:
            self.status = "COURSE_COMPLETE"
            return
        self.current_stage += 1
        self.visited_stages.append(self.current_stage)

    def pause(self):
        self.paused = True
        self.status = "PAUSED"

    def resume(self):
        self.paused = False
        self.status = "STAGE_ACTIVE"


class CourseJourneyTest(unittest.TestCase):
    def test_ordinary_vulkan_question_does_not_start_course(self):
        journey = CourseJourney()
        self.assertFalse(journey.start(explicit=False))
        self.assertEqual(journey.status, "NOT_STARTED")

    def test_unknown_timeout_and_skip_question_reveal_without_advancing(self):
        journey = CourseJourney()
        journey.start()
        self.assertEqual(journey.needs_help("unknown"), "hint_1")
        self.assertEqual(journey.needs_help("timeout"), "hint_2")
        self.assertEqual(journey.skip_question(), "reveal")
        self.assertEqual(journey.current_stage, 0)
        self.assertEqual(journey.revealed_questions, [(0, "opening")])

    def test_skip_stage_is_not_completion(self):
        journey = CourseJourney()
        journey.start()
        journey.skip_stage()
        self.assertEqual(journey.skipped_stages, [0])
        self.assertEqual(journey.completed_stages, [])
        self.assertEqual(journey.current_stage, 1)

    def test_pause_and_resume_preserve_stage(self):
        journey = CourseJourney()
        journey.start()
        journey.complete_stage()
        journey.pause()
        journey.resume()
        self.assertEqual(journey.current_stage, 1)
        self.assertEqual(journey.status, "STAGE_ACTIVE")

    def test_complete_course_visits_stage_zero_through_nine(self):
        journey = CourseJourney()
        journey.start()
        while journey.status != "COURSE_COMPLETE":
            journey.complete_stage()
        self.assertEqual(journey.visited_stages, list(range(10)))
        self.assertEqual(journey.completed_stages, list(range(10)))
        self.assertEqual(journey.skipped_stages, [])

    def test_mixed_full_route_covers_all_controls(self):
        journey = CourseJourney()
        journey.start()
        journey.needs_help("unknown")
        journey.skip_question()
        journey.complete_stage()  # 0
        journey.needs_help("timeout")
        journey.complete_stage()  # 1
        journey.skip_stage()      # 2
        journey.pause()
        journey.resume()
        while journey.status != "COURSE_COMPLETE":
            journey.complete_stage()
        self.assertEqual(journey.visited_stages, list(range(10)))
        self.assertEqual(journey.skipped_stages, [2])
        self.assertNotIn(2, journey.completed_stages)
        self.assertEqual(journey.status, "COURSE_COMPLETE")


if __name__ == "__main__":
    unittest.main()
