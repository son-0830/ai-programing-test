from pathlib import Path
import pandas as pd
from analysis import 정제, 반별평균

BASE_DIR = Path(__file__).resolve().parent
BON = 정제(pd.read_csv(BASE_DIR / "scores_2026.csv"))
MINI = 정제(pd.read_csv(BASE_DIR / "mini.csv"))


def test_정제하면_100행이_남는다():
    assert len(BON) == 100


def test_반은_두_종류만_남는다():
    assert sorted(BON["반"].unique()) == ["1반", "2반"]


def test_그룹합이_전체합과_같다():
    assert BON.groupby("반")["점수"].sum().sum() == BON["점수"].sum()


def test_손계산과_일치한다():
    assert 반별평균(MINI)["1반"] == 80.