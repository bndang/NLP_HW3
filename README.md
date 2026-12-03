# HW03 – Phân tích cảm xúc trên IMDB

Xây dựng bộ phân loại cảm xúc cho nhận xét phim IMDB:

- `0`: Negative (tiêu cực)
- `1`: Positive (tích cực)

Giữ cố định mô hình **Linear SVM** và so sánh ba cách biểu diễn văn bản:

1. BoW – `CountVectorizer`
2. TF-IDF – `TfidfVectorizer`
3. TF-IDF + unigram/bigram – `TfidfVectorizer(ngram_range=(1, 2))`

# Kết quả thực nghiệm ở trong file classification_reports.txt trong folder results.

# Nhận xét kết quả thực nghiệm

- Sau khi tiến hành thực nghiệm trên bộ dữ liệu IMDB với 25.000 mẫu huấn luyện và 25.000 mẫu kiểm thử, nhóm thu được kết quả như sau:

- Trong ba phương pháp được thử nghiệm, Bag of Words (BoW) đạt Accuracy và Macro-F1 là 83.47%. Phương pháp TF-IDF cải thiện kết quả lên 86.44%. Đặc biệt, phương pháp TF-IDF kết hợp n-gram (1,2) đạt kết quả cao nhất với Accuracy và Macro-F1 đều đạt 88.46%.

- Kết quả cho thấy việc sử dụng TF-IDF giúp mô hình đánh giá mức độ quan trọng của từ tốt hơn so với BoW. Bên cạnh đó, việc kết hợp Unigram và Bigram giúp mô hình khai thác thêm thông tin từ các cụm từ gồm hai từ liên tiếp, góp phần nâng cao hiệu quả phân loại cảm xúc.

- Nhìn chung, TF-IDF kết hợp n-gram (1,2) là phương pháp có hiệu quả tốt nhất trong phạm vi thực nghiệm này.
