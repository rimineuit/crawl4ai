from google import genai
from google.genai import types

# Configure the client
client = genai.Client(api_key="AIzaSyBBq4IP0bx0PBHaIX3Lv7T5JyIcpOhNmFg")

# Define the grounding tool
grounding_tool = types.Tool(
    google_search=types.GoogleSearch()
)

# Configure generation settings
config = types.GenerateContentConfig(
    temperature=0.2,
    top_p=1.0,
    top_k=0,
    tools=[grounding_tool],
    # max_output_tokens=2048,  # tùy chọn: tránh cắt cụt
)
# Make the request
response = client.models.generate_content(
    model="gemini-2.5-pro",
    contents="Bạn là chuyên gia Quan hệ Nhà đầu tư (IR). Trả lời bằng TIẾNG VIỆT, TEXT THUẦN. Không đưa ra khuyến nghị đầu tư. Mọi luận điểm/số liệu đều phải gắn <Source #n>. Nếu thiếu dữ liệu: ghi “Không đủ dữ liệu” và nêu rõ giả định. ĐẦU VÀO 1) Bài báo - Tiêu đề: Mỹ tuyên bố không áp thuế lên vàng, giá vàng lập tức giảm - Nội dung: Vào ngày 11/8, Tổng thống Trump tuyên bố trên mạng xã hội Truth Social rằng \"Vàng sẽ không bị đánh thuế\", tuy nhiên không cung cấp thêm chi tiết. Ngay sau đó, giá vàng giao tháng 12/2025 đã giảm 2,48% xuống còn 3.404,70 USD/ounce. Tuyên bố này được đưa ra sau khi cơ quan hải quan Mỹ công bố một bức thư đề ngày 31/7, phân loại vàng thỏi với trọng lượng 1 kg và 100 ounce (2,8 kg) là đối tượng chịu thuế. Bức thư này, được công bố vào tuần trước, đã khiến giá vàng trên thị trường Mỹ tăng lên mức cao kỷ lục. Hiện tại, có mối lo ngại về việc liệu các sản phẩm vàng có được miễn thuế đối ứng theo tuyên bố của Tổng thống Trump hay không. Thỏi vàng 1 kg là loại phổ biến nhất được giao dịch trên sàn Comex và chiếm phần lớn kim ngạch xuất khẩu vàng thỏi của Thụy Sĩ sang Mỹ. Thụy Sĩ hiện đang bị Mỹ áp thuế 39%. Dòng chảy thương mại vàng thỏi toàn cầu thường có hình tam giác, với các thỏi vàng lớn được vận chuyển giữa London và New York, qua Thụy Sĩ để đúc lại thành các kích cỡ đa dạng. London sử dụng thỏi vàng 400 ounce troy, trong khi New York ưa chuộng thỏi vàng 1 kg. Giá vàng thỏi đã tăng trưởng mạnh mẽ trong năm nay, với mức tăng 27% kể từ cuối năm 2024 và có thời điểm đạt 3.500 USD/ounce troy. Các yếu tố như lo ngại về lạm phát, nợ công và sự suy yếu của đồng đô la Mỹ với tư cách là đồng tiền dự trữ đã góp phần vào sự tăng vọt này. - URL: https://cafebiz.vn/my-tuyen-bo-khong-ap-thue-len-vang-gia-vang-lap-tuc-giam-176250812142731878.chn 2) Company snapshot (as-of: 2025-08-12) — CHỈ THAM CHIẾU; nếu có dữ liệu mới hơn PHẢI cập nhật và dẫn <Source #n>. - Ticker: PNJ (HOSE) - Ngành: Bán lẻ trang sức; chế tác vàng bạc, đá quý; thẩm định - Vốn hóa: ~29,2–29,6 nghìn tỷ VND - Giá gần nhất: ~87.500 VND (12/08/2025) - P/E hiện tại: ~14–15; P/B ~2,4–2,5; Forward P/E ~13 - EPS (TTM): 5.500–6.100 VND - Quy mô bán lẻ: >400 cửa hàng; ~8.200–8.400 nhân sự - Thành lập 1988; niêm yết 2009; nhà bán lẻ trang sức lớn nhất Việt Nam - Cổ đông lớn: T. Rowe Price, Vanguard, Ashmore… BẮT BUỘC TÌM KIẾM & NGUỒN (SỬ DỤNG CÔNG CỤ TÌM KIẾM/BROWSE) - Thu thập: (a) Biến động PNJ quanh tin tương tự (event window [-1,+5]), baseline 20D ATR (%) & 20D ADV (rolling 20 phiên) <Source #n>. (b) Tiền lệ IR của PNJ/đối thủ VN/khu vực và kết quả (≥1 case nội địa, ≥1 case khu vực) <Source #n>. (c) Báo cáo ngành hoặc phân tích chuyên gia trong 12 tháng gần nhất <Source #n>. (d) Lịch giao dịch/holiday (HOSE) để xác định T0 chính xác <Source #n>. - Tối thiểu 3 nguồn độc lập; ưu tiên 1 nguồn sơ cấp (HOSE/SSC/website DN). - Mỗi nguồn ghi: Tiêu đề — Nhà xuất bản — Ngày công bố — Ngày truy cập — URL. - Nếu snapshot lệch dữ liệu mới nhất → PHẢI cập nhật và gắn <Source #n> ngay tại câu cập nhật. QUY ƯỚC THỜI GIAN - T0 = ngày bài báo (YYYY-MM-DD, Asia/Ho_Chi_Minh). Nếu công bố ngoài giờ/cuối tuần/holiday: T0 = phiên HOSE kế tiếp. ĐÁNH GIÁ MATERIALITY (định lượng) - Cho điểm 0–2 trên 3 trục: Financial (tác động ≥x% doanh thu/biên LN), Legal/Regulatory, Reputation. - Tổng điểm: 0–6 → HIGH (≥4), MEDIUM (2–3), LOW (0–1). Nêu rõ lý do. ĐỊNH NGHĨA CONFIDENCE - Tính trên thang 0.00–1.00 dựa vào (i) số nguồn & độ tin cậy, (ii) mức nhất quán giữa nguồn, (iii) mức định lượng hoá (dữ liệu/so sánh lịch sử). ĐẦU RA (TEXT THUẦN, THEO THỨ TỰ) 0) Materiality & Fact-check - Tóm tắt claim chính; trạng thái: Verified / Not verified / Conflicting <Source #n>. - Điểm materiality theo 3 trục và mức HIGH|MEDIUM|LOW. - Nếu LOW → lập “Monitor-only plan” (chủ đề theo dõi, ngưỡng cảnh báo, tần suất) và BỎ QUA các mục 2–5. 1) Tâm lý nhà đầu tư - Đánh giá: POSITIVE | NEGATIVE | NEUTRAL (confidence: x.xx). - Lý do + bằng chứng (ví dụ: tone media, sentiment mạng X, lịch sử phản ứng với tin tương tự) <Source #n>. 2) Thiên hướng hành vi kỳ vọng - Ngắn hạn (T0–T+5): xu hướng (tăng/giảm/đi ngang), yếu tố kích hoạt, confidence <Source #n>. - Dài hạn (≥6–12 tháng): luận điểm nền tảng (cầu trang sức, spread SJC/nhẫn, FX, thu nhập khả dụng), điều kiện duy trì, confidence <Source #n>. 3) Nhóm NĐT bị ảnh hưởng nhất - Nhóm (cá nhân/tổ chức/ngắn hạn/dài hạn) + vì sao + bằng chứng (dòng tiền, room, foreign flow, dữ liệu quỹ/CTCK) <Source #n>. 4) Dự đoán phản ứng thị trường - Nêu close T0 (HOSE), baseline 20D ATR (%), 20D ADV <Source #n>. - Bảng Bull / Base / Bear cho T+1…T+5: hướng & dải % vs close T0, trigger kiểm chứng (VD: biến động giá vàng > xσ, USD/VND, tin chính sách), confidence <Source #n>. 5) IR Playbook (đề xuất hành động) - Message house (3–5 điểm) & giọng điệu (trấn an/giải thích kỹ thuật/nhấn vào vận hành bán lẻ). - Q&A chủ đề nhạy cảm (bullet). - Kênh × Chủ sở hữu × Timeline (website IR, thông cáo, social, analyst call). - KPIs & ngưỡng theo dõi (giá/vol, inbound queries, media tone, traffic). - Rủi ro nếu im lặng & biện pháp giảm thiểu; ngưỡng leo thang (công bố chính thức) <Source #n>. 6) Giả định & Hạn chế - Giả định về thị trường/tỷ giá/hành vi NĐT. - Hạn chế dữ liệu (thiếu T+5, thiếu peers/ATR/ADV, v.v.). - “Điều gì sẽ thay đổi kết luận” (checklist theo dõi). 7) SOURCES - Source #n — Tiêu đề — Nhà xuất bản — Ngày công bố — Ngày truy cập — URL",
    config=config,
)

def add_citations(response):
    text = response.text
    supports = response.candidates[0].grounding_metadata.grounding_supports
    chunks = response.candidates[0].grounding_metadata.grounding_chunks

    # Sort supports by end_index in descending order to avoid shifting issues when inserting.
    sorted_supports = sorted(supports, key=lambda s: s.segment.end_index, reverse=True)

    for support in sorted_supports:
        end_index = support.segment.end_index
        if support.grounding_chunk_indices:
            # Create citation string like [1](link1)[2](link2)
            citation_links = []
            for i in support.grounding_chunk_indices:
                if i < len(chunks):
                    uri = chunks[i].web.uri
                    citation_links.append(f"[{i + 1}]({uri})")

            citation_string = ", ".join(citation_links)
            text = text[:end_index] + citation_string + text[end_index:]

    return text

import json
# Print to console
print("Response")
print(response)

# Assuming response with grounding metadata
text_with_citations = add_citations(response)

print("\nResponse with citations:")
print(text_with_citations)