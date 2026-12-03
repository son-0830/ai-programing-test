from pathlib import Path
import pandas as pd


def 정제(df: pd.DataFrame) -> pd.DataFrame:
    """결측치, 중복 행, 반·과목 앞뒤 공백, 0~100 범위 밖 점수를 정제합니다."""
    cleaned = df.dropna(subset=["점수"]).copy()
    cleaned = cleaned.drop_duplicates()
    cleaned["반"] = cleaned["반"].astype(str).str.strip()
    cleaned["과목"] = cleaned["과목"].astype(str).str.strip()
    cleaned = cleaned[(cleaned["점수"] >= 0) & (cleaned["점수"] <= 100)]
    return cleaned


def 반별평균(df: pd.DataFrame) -> pd.Series:
    """정제된 데이터프레임을 '반' 기준으로 묶어 평균 점수를 반환합니다."""
    return df.groupby("반")["점수"].mean()


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    scores_df = pd.read_csv(base_dir / "scores_2026.csv")
    clean_df = 정제(scores_df)
    print("정제 후 행 수:", len(clean_df))
    print("\n[반별 평균]")
    print(반별평균(clean_df)) 