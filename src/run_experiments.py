from pathlib import Path
import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix

from src.data_loader import download_and_extract, load_split
from src.text_preprocessing import clean_text


RESULTS_DIR = Path("results")
MIN_DF = 2
RANDOM_STATE = 42


def build_experiments():
    """Return the three feature configurations required for comparison."""
    common = {
        "stop_words": "english",
        "preprocessor": clean_text,
        "min_df": MIN_DF,
    }
    return {
        "BoW": CountVectorizer(**common),
        "TF-IDF": TfidfVectorizer(**common),
        "TF-IDF + n-gram (1,2)": TfidfVectorizer(
            **common,
            ngram_range=(1, 2),
        ),
    }


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    root = download_and_extract()
    X_train, y_train = load_split(root, "train")
    X_test, y_test = load_split(root, "test")

    print(f"Số review train: {len(X_train):,}")
    print(f"Số review test : {len(X_test):,}")
    print("Nhãn: 0 = Negative, 1 = Positive")

    summary = []
    report_lines = []

    for name, vectorizer in build_experiments().items():
        print(f"\n{'=' * 65}\nĐang chạy: {name}")

        # Pipeline bảo đảm vectorizer chỉ học từ tập train, tránh data leakage.
        model = Pipeline([
            ("vectorizer", vectorizer),
            ("classifier", LinearSVC()),
        ])

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)
        macro_f1 = f1_score(y_test, predictions, average="macro")

        summary.append({
            "Feature": name,
            "Model": "Linear SVM (LinearSVC)",
            "Accuracy": accuracy,
            "Macro-F1": macro_f1,
        })

        safe_name = (
            name.lower()
            .replace(" ", "_")
            .replace("+", "plus")
            .replace(",", "")
            .replace("(", "")
            .replace(")", "")
        )
        pd.DataFrame({
            "text": X_test,
            "y_true": y_test,
            "y_pred": predictions,
        }).to_csv(RESULTS_DIR / f"predictions_{safe_name}.csv", index=False)

        report = classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["Negative", "Positive"],
            digits=4,
            zero_division=0,
        )
        matrix = confusion_matrix(y_test, predictions, labels=[0, 1])

        report_lines.append(
            f"\n{'=' * 65}\n{name}\n"
            f"Accuracy: {accuracy:.4f}\n"
            f"Macro-F1: {macro_f1:.4f}\n\n"
            f"{report}\nConfusion matrix:\n{matrix}\n"
        )

        print(f"Accuracy: {accuracy:.4f}")
        print(f"Macro-F1: {macro_f1:.4f}")

    result_df = pd.DataFrame(summary)
    result_df.to_csv(RESULTS_DIR / "comparison.csv", index=False)
    (RESULTS_DIR / "classification_reports.txt").write_text(
        "\n".join(report_lines), encoding="utf-8"
    )

    print("\nBẢNG SO SÁNH")
    print(result_df.to_string(index=False))
    print(f"\nĐã lưu kết quả trong thư mục: {RESULTS_DIR.resolve()}")


if __name__ == "__main__":
    main()
