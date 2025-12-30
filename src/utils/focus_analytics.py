class FocusAnalytics:
    def __init__(self):
        self.total_frames = 0
        self.focus_score_sum = 0.0

    def update(self, status):
        score_map = {
            "FOCUSED": 1.0,
            "DROWSY": 0.2,
            "DISTRACTED": 0.0
        }

        self.total_frames += 1
        self.focus_score_sum += score_map.get(status, 0.0)

        return self.get_focus_percentage()

    def get_focus_percentage(self):
        if self.total_frames == 0:
            return 0.0
        return (self.focus_score_sum / self.total_frames) * 100
