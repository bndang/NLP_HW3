# HW03 – Đáp án và nhận xét

## Bài toán

Phân tích cảm xúc (sentiment analysis) trên bộ dữ liệu IMDB. Mỗi nhận xét phim được gán một trong hai nhãn:

- `0`: Negative – nhận xét tiêu cực.
- `1`: Positive – nhận xét tích cực.

Bộ dữ liệu chính thức có 50.000 nhận xét, gồm 25.000 mẫu train và 25.000 mẫu test. Chương trình sử dụng hai tập đã được chia sẵn này.

## 1. Phương pháp thực nghiệm

Giữ cố định mô hình **Linear SVM** và thay đổi cách biểu diễn văn bản:

| Thí nghiệm | Biểu diễn đặc trưng | Cấu hình |
|---|---|---|
| 1 | BoW | `CountVectorizer` |
| 2 | TF-IDF | `TfidfVectorizer` |
| 3 | TF-IDF + n-gram | `TfidfVectorizer(ngram_range=(1, 2))` |

Tiền xử lý: loại bỏ thẻ HTML, giải mã HTML entity, chuẩn hóa khoảng trắng và chuyển chữ thường. Vectorizer dùng `stop_words="english"` và `min_df=2`.

Mỗi thí nghiệm dùng cùng tập train, cùng tập test và cùng mô hình Linear SVM để việc so sánh tập trung vào ảnh hưởng của cách biểu diễn đặc trưng.

## 2. Chỉ số đánh giá

- **Accuracy**: tỷ lệ dự đoán đúng trên tổng số mẫu.
- **Macro-F1**: tính F1 riêng cho từng lớp rồi lấy trung bình cộng, không ưu tiên lớp nào.

## 3. Kết quả thực nghiệm

> Chạy `python -m src.run_experiments` trước. Sau đó chép số liệu thực tế từ `results/comparison.csv` vào bảng dưới đây. Không tự điền số liệu khi chưa chạy.

| Cách biểu diễn | Mô hình | Accuracy | Macro-F1 |
|---|---|---:|---:|
| BoW | Linear SVM | ... | ... |
| TF-IDF | Linear SVM | ... | ... |
| TF-IDF + n-gram (1, 2) | Linear SVM | ... | ... |

## 4. Nhận xét

Hoàn thiện sau khi có kết quả chạy thực tế:

1. Cách biểu diễn đạt Accuracy cao nhất: **...**
2. Cách biểu diễn đạt Macro-F1 cao nhất: **...**
3. Chênh lệch Accuracy giữa mô hình tốt nhất và BoW: **...**
4. TF-IDF có thể cải thiện so với BoW vì trọng số IDF giảm ảnh hưởng của những từ xuất hiện phổ biến trong nhiều văn bản.
5. N-gram có thể nắm bắt cụm từ liên tiếp như “not good”, qua đó giữ lại một phần thông tin thứ tự từ mà BoW unigram không thể hiện. Tuy nhiên, n-gram làm tăng số chiều đặc trưng.

## 5. Kết luận

Thí nghiệm so sánh ba cách biểu diễn văn bản với cùng mô hình Linear SVM trên dữ liệu IMDB. Kết luận cuối cùng cần dựa trên Accuracy và Macro-F1 thu được khi chạy chương trình, không nên khẳng định trước cách nào tốt nhất.

## 6. Tài liệu tham khảo

- Stanford AI – IMDB Large Movie Review Dataset: https://ai.stanford.edu/~amaas/data/sentiment/
- Scikit-learn – CountVectorizer: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.CountVectorizer.html
- Scikit-learn – TfidfVectorizer: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- Scikit-learn – LinearSVC: https://scikit-learn.org/stable/modules/generated/sklearn.svm.LinearSVC.html
