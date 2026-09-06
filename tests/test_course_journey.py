import unittest


class CourseJourney:
    """Deterministic contract model for the documented conversation state machine."""

    def __init__(self):
        self.status = "NOT_STARTED"
        self.current_stage = None
        self.current_level = 0
        self.current_question = "opening"
        self.completed_stages = []
        self.skipped_stages = []
        self.revealed_questions = []
        self.weak_points = []
        self.review_history = []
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

    def foundation_complete(self):
        return set(range(10)) <= set(self.completed_stages)

    def enter_level(self, level):
        required = {1: self.foundation_complete(), 2: self.current_level >= 1}
        if not required.get(level, False):
            return "preview_only"
        self.current_level = level
        self.current_stage = {1: 10, 2: 14}[level]
        self.status = "STAGE_ACTIVE"
        self.visited_stages.append(self.current_stage)
        return "entered"

    def review(self, quiz_id, result):
        self.review_history.append({"quiz": quiz_id, "result": result})
        if result == "misconception":
            self.weak_points.append(quiz_id)
        return quiz_id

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

    def test_level_two_request_before_foundation_gives_preview_only(self):
        journey = CourseJourney()
        journey.start()
        journey.complete_stage()  # 0
        self.assertEqual(journey.current_stage, 1)
        self.assertEqual(journey.enter_level(1), "preview_only")
        self.assertEqual(journey.current_stage, 1)
        self.assertEqual(journey.current_level, 0)
        self.assertEqual(journey.enter_level(2), "preview_only")
        self.assertEqual(journey.current_stage, 1)

    def test_level_entry_requires_previous_level(self):
        journey = CourseJourney()
        journey.start()
        while journey.status != "COURSE_COMPLETE":
            journey.complete_stage()
        self.assertEqual(journey.enter_level(2), "preview_only")
        self.assertEqual(journey.enter_level(1), "entered")
        self.assertEqual(journey.current_stage, 10)
        self.assertEqual(journey.current_level, 1)
        for stage in range(10, 14):
            journey.complete_stage()
        self.assertEqual(journey.enter_level(2), "entered")
        self.assertEqual(journey.current_stage, 14)
        self.assertEqual(journey.current_level, 2)

    def test_review_records_history_without_changing_route(self):
        journey = CourseJourney()
        journey.start()
        journey.complete_stage()  # 0
        before = (journey.current_stage, journey.status)
        self.assertEqual(journey.review("quiz-stage-00-why-vulkan", "understood"),
                         "quiz-stage-00-why-vulkan")
        journey.review("quiz-stage-00-why-vulkan", "misconception")
        self.assertEqual(journey.current_stage, before[0])
        self.assertEqual(journey.status, before[1])
        self.assertEqual(len(journey.review_history), 2)
        self.assertEqual(journey.weak_points[-1], "quiz-stage-00-why-vulkan")


if __name__ == "__main__":
    unittest.main()
