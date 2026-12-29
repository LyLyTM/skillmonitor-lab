# skillmonitor-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract về
**SkillMonitor: Applicability-Driven Dynamic Skill Injection for LLM
Agents** (arXiv:2612.44826, Xi Wang + 5 tác giả, nộp 28/12/2026).
Chỉ đọc abstract; repo này **không** tái lập SkillMonitor, monitor
cross-encoder 0,6B, LLM judge hay benchmark nào. Mọi mô hình đồ chơi
đều ghi rõ là đồ chơi.

## Bối cảnh từ abstract

- SkillMonitor khai thác quỹ đạo thất bại để trích skill kèm đặc trưng
  ngữ cảnh áp dụng, tổng hợp dữ liệu có tín hiệu applicability rõ ràng
  để huấn luyện một monitor cross-encoder nhẹ **0,6B**. Khi chạy,
  monitor quyết định ở mỗi bước có tiêm skill hay không, với một LLM
  judge kiểm chứng quyết định.
- Thử nghiệm với **Qwen3.5-9B** và **DeepSeek-V4-Flash** trên AppWorld,
  GAIA, BFCL-V3 và τ²-bench: hoàn thành tác vụ macro-average tăng
  tương đối **9,4%** và **3,1%** so với progressive disclosure.
- So sánh matched-cost chỉ trên Qwen3.5-9B: dùng ít hơn **22-35%**
  token và ít hơn **48-59%** thời gian thực thi so với một baseline
  dynamic experience-injection mạnh, đồng thời hoàn thành trung bình
  cao hơn **4,70 điểm phần trăm**.

Abstract không nêu: tỉ lệ hoàn thành tuyệt đối của bất kỳ cấu hình nào,
kết quả từng benchmark/số task, phương sai/seed, token và thời gian
tuyệt đối, tên baseline dynamic, danh tính và chi phí của LLM judge
(có tính vào token/thời gian không), tỉ lệ tiêm skill, kích thước thư
viện skill, hay so sánh matched-cost cho DeepSeek-V4-Flash.

## Phát hiện

- **Tăng tương đối không có tử số:** +9,4% tương đối là +2,82/+4,70/
  +6,58 điểm nếu baseline đồ chơi là 30/50/70%; +3,1% là +0,93/+1,55/
  +2,17 điểm. Tỉ lệ hai mức tăng là 94/31 ≈ 3,03 lần. Trần logic:
  baseline Qwen không thể vượt ~91,41% và DeepSeek không vượt ~96,99%
  (nếu không, kết quả vượt 100%). Không có tỉ lệ tuyệt đối nên không
  biết hai model đang ở vùng nào của thang.
- **Macro-average trên 4 benchmark giấu phân bổ:** abstract không rõ
  macro-average lấy trên tỉ lệ hoàn thành rồi mới tính tương đối, hay
  trung bình các mức tăng tương đối từng benchmark. Theo cách đọc đồ
  chơi thứ hai, tổng mức tăng tương đối của Qwen là 37,6 điểm trên 4
  benchmark — tương thích với một benchmark gánh toàn bộ (+37,6) và ba
  benchmark còn lại bằng 0, hoặc một benchmark âm được bù bởi các
  benchmark khác. Trọng số bằng nhau bất kể số task từng benchmark
  cũng không kiểm chứng được vì số task không nêu.
- **Thời gian giảm sâu hơn token một cách có hệ thống:** token còn
  65-78%, thời gian còn 41-52%. Abstract không nói đầu nào của khoảng
  này ghép với đầu nào của khoảng kia, nên thời gian trên mỗi token so
  với baseline nằm trong [41/78; 52/65] ≈ [52,6%; 80,0%] — tức mỗi
  token cũng nhanh hơn 20,0-47,4%, không chỉ ít token hơn. Điều đó hàm
  ý ít bước hơn, sinh ngắn hơn, hoặc baseline tốn thời gian ngoài sinh
  token; abstract không phân rã. Khoảng tiết kiệm token rộng 13 điểm
  (đầu trên gấp 35/22 ≈ 1,59 lần đầu dưới), khoảng thời gian rộng 11
  điểm (59/48 ≈ 1,23 lần) — khoảng này trải trên benchmark nào cũng
  không nêu.
- **Hiệu quả trên mỗi token (đồ chơi):** +4,70 điểm hoàn thành trong
  khi token còn 65-78%: với baseline đồ chơi 50% → 54,7%, hoàn thành
  trên mỗi token gấp 1,40-1,68 lần baseline; baseline 30% → 34,7% cho
  1,48-1,78 lần. Đây là hệ quả số học của hai con số đã nêu, nhưng
  baseline tuyệt đối thật không có nên hệ số thật không xác định.
- **Hai baseline, không giao nhau:** +9,4%/+3,1% đo so với progressive
  disclosure (chi phí của nó không nêu); 22-35%/48-59%/+4,70 đo so với
  baseline dynamic experience-injection (mức tăng tương đối so với nó
  không nêu, tên cũng không). Không ghép được thành một bức tranh
  chi phí-hiệu quả duy nhất, và matched-cost chỉ có cho 1/2 model —
  DeepSeek-V4-Flash không có số token/thời gian nào.
- **Monitor rẻ theo tham số, judge không có giá:** monitor 0,6B bằng
  đúng 1/15 ≈ 6,67% tham số của agent 9B, nhưng nó chạy ở mỗi bước và
  một LLM judge kiểm chứng mỗi quyết định. Abstract không nêu judge là
  model nào, gọi bao nhiêu lần, và chi phí judge/monitor có nằm trong
  22-35% token và 48-59% thời gian đã báo hay không — phần "nhẹ" của
  hệ thống vì thế chưa định giá được.
- **Độ chính xác trình bày lệch nhau và một trùng hợp số:** +4,70 điểm
  ghi hai chữ số thập phân (khoảng làm tròn [4,695; 4,705)) trong khi
  +9,4%/+3,1% chỉ một chữ số ([9,35; 9,45) và [3,05; 3,15)). Trùng
  hợp: +9,4% tương đối bằng đúng +4,70 điểm tại baseline đúng 50% —
  nhưng hai con số thuộc hai baseline khác nhau nên không được đọc
  thành cùng một hiệu ứng.

## Chạy

```bash
python3 -m unittest discover tests
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the SkillMonitor abstract
(arXiv:2612.44826): a 0.6B cross-encoder monitor decides per step
whether to inject a skill, verified by an LLM judge. Reported relative
macro-average completion gains over progressive disclosure are 9.4%
(Qwen3.5-9B) and 3.1% (DeepSeek-V4-Flash) across four benchmarks, with
no absolute rates — at toy baselines of 30/50/70% those are
+2.82/+4.70/+6.58 and +0.93/+1.55/+2.17 points, and the baselines
cannot exceed about 91.41% and 96.99%. Matched-cost numbers exist only
for Qwen and against a different baseline: 22-35% fewer tokens and
48-59% less time with +4.70 points completion, which implies time per
token also fell to somewhere in [52.6%, 80.0%] of baseline, a
decomposition the abstract never gives. The monitor is exactly 1/15 of
the 9B agent's parameters but runs every step alongside an unpriced LLM
judge. Abstract-only; no reimplementation.
