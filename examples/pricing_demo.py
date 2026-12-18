"""先剪再挑：用四趟航班的小例子，演示两个检验数怎么配合。"""
from dataclasses import dataclass, field

EPS = 1e-6


@dataclass
class Duty:
    name: str
    cost: int          # 班次成本
    link_dual: int     # 连接约束的对偶值
    flight_dual: int   # 所含航班的对偶值合计


@dataclass
class Roster:
    name: str
    crew_cost: int
    crew_dual: int = 0
    standard: int = 0
    strengthened: int = 0
    duties: list = field(default_factory=list)

    def add(self, duty):
        self.duties.append(duty)
        self.standard -= duty.link_dual
        self.strengthened += duty.cost - duty.flight_dual

    def close(self):
        self.standard += self.crew_cost - self.crew_dual
        self.strengthened += self.crew_cost - self.crew_dual


def select(rosters, keep, rule="hybrid"):
    gate = "standard" if rule == "standard" else "strengthened"
    order = "strengthened" if rule == "strengthened" else "standard"
    passed = [r for r in rosters if getattr(r, gate) < -EPS]
    passed.sort(key=lambda r: getattr(r, order))
    return passed[:keep]


if __name__ == "__main__":
    bing = Roster("丙", crew_cost=800)
    for duty in (Duty("班次C", 2200, 800, 2000), Duty("班次D", 2200, 800, 2000)):
        bing.add(duty)
        print(duty.name, bing.standard, bing.strengthened)
    bing.close()
    print("丙", bing.standard, bing.strengthened)

    others = [Roster("二号", 0, 0, -600, -100), Roster("三号", 0, 0, -400, -300),
              Roster("四号", 0, 0, 200, 600)]
    for rule in ("standard", "hybrid", "strengthened"):
        print(rule, [r.name for r in select([bing] + others, 3, rule)])
