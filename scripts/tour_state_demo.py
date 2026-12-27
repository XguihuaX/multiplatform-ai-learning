"""Offline example for the SoullinkLife lesson. No author code or model calls."""
from dataclasses import dataclass


@dataclass
class Tour:
    place: str = "校门"
    goal: str = "操场"
    phase: str = "停留"
    revision: int = 0

    def change(self, phase, *, place=None, goal=None):
        self.revision += 1
        self.phase = phase
        if place is not None:
            self.place = place
        if goal is not None:
            self.goal = goal

    def accept(self, revision, line):
        if revision != self.revision or self.phase == "结束":
            return "丢弃过期台词"
        return line


def demo():
    tour = Tour()
    gate = tour.revision
    tour.change("移动")
    assert tour.place == "校门"
    print(tour.accept(gate, "校门口的树开花了。"))
    tour.change("停留", place="操场")
    print(tour.accept(tour.revision, "跑道在这边。"))
    tour.change("移动", goal="教室")
    tour.change("受阻")
    assert tour.place == "操场" and tour.goal == "教室"
    print(tour.accept(tour.revision, "还没到教室，我先看看路。"))
    tour.change("停留", place="教室")
    reply = tour.revision
    print(tour.accept(reply, "已经进教室了。"))
    tour.change("结束")
    assert tour.accept(reply, "看看讲台。") == "丢弃过期台词"
    assert tour.accept(tour.revision, "再聊一句。") == "丢弃过期台词"
    print("结束后无新播报")


if __name__ == "__main__":
    demo()
