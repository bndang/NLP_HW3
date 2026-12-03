# HW03 – Bài 3: Phân tích cảm xúc trên IMDB

## 1. Dữ liệu thực nghiệm

Sử dụng bộ dữ liệu IMDB Stanford Large Movie Review Dataset:

- Tập huấn luyện (Train): 25.000 mẫu.
- Tập kiểm thử (Test): 25.000 mẫu.
- Nhãn `0`: Negative (tiêu cực).
- Nhãn `1`: Positive (tích cực).

**Mô hình sử dụng:** Linear SVM (`LinearSVC`).

**Ba phương pháp biểu diễn văn bản:**

- BoW (`CountVectorizer`).
- TF-IDF (`TfidfVectorizer`).
- TF-IDF kết hợp Unigram và Bigram (`ngram_range=(1,2)`).

## 2. So sánh kết quả thực nghiệm

Dựa trên kết quả đánh giá trên 25.000 mẫu kiểm thử, nhóm thu được:

| Phương pháp           |   Accuracy |   Macro-F1 |
| --------------------- | ---------: | ---------: |
| BoW                   |     83.47% |     83.47% |
| TF-IDF                |     86.44% |     86.44% |
| TF-IDF + n-gram (1,2) | **88.46%** | **88.46%** |

**Dựa trên các chỉ số Accuracy và Macro-F1:**

- BoW đạt kết quả thấp nhất với 83.47%.
- TF-IDF cải thiện 2.97 điểm phần trăm so với BoW.
- TF-IDF kết hợp n-gram (1,2) đạt kết quả cao nhất, tăng 4.99 điểm phần trăm so với BoW.

Ngoài ra, dựa trên Confusion Matrix, số lượng dự đoán sai của từng phương pháp như sau:

| Phương pháp           | Dự đoán sai |
| --------------------- | ----------: |
| BoW                   |       4.133 |
| TF-IDF                |       3.389 |
| TF-IDF + n-gram (1,2) |   **2.884** |

## 3. Kết luận

Qua thực nghiệm, TF-IDF cho kết quả tốt hơn BoW nhờ khả năng đánh giá mức độ quan trọng của từ. Khi kết hợp thêm Unigram và Bigram, mô hình có thể khai thác thêm thông tin từ các cụm từ liên tiếp, giúp cải thiện hiệu quả phân loại.

**TF-IDF kết hợp n-gram (1,2) là phương pháp tốt nhất trong ba phương pháp được thử nghiệm**, với Accuracy và Macro-F1 cùng đạt 88.46%, đồng thời có số lượng dự đoán sai thấp nhất.
