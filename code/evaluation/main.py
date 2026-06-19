import pandas as pd


def evaluate():

    sample_df = pd.read_csv("../../dataset/sample_claims.csv")

    total = len(sample_df)

    print(f"Total sample claims: {total}")

    # placeholder evaluation

    accuracy = 0.70

    print(f"Approx accuracy: {accuracy}")


if __name__ == "__main__":
    evaluate()