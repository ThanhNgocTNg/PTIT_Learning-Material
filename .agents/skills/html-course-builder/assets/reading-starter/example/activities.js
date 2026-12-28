const a = require('../engine/activity-helpers');

module.exports = {
  's1-l1': {
    entry: {
      ...a.contrast('Chọn khâu cần kiểm tra trước', 'Phương án nào dựa trên số liệu của cả hai tuần?',
        'Tăng ngân sách quảng cáo vì số đơn giảm từ 60 xuống 42.',
        'Kiểm tra trang sản phẩm vì lượt xem tăng nhưng số đơn giảm.', 1,
        'Lượt xem tăng từ 2.000 lên 2.100, nên lượng truy cập chưa phải khâu cần xử lý đầu tiên.',
        'So lượt xem của hai tuần trước khi chọn.'),
      brief: {
        purpose: 'Nhận diện khâu cần kiểm tra khi số đơn hàng thay đổi.',
        context: 'Gốm Mây có 60 đơn ở tuần 1 và 42 đơn ở tuần 2; lượt xem lần lượt là 2.000 và 2.100.',
        steps: ['Chọn phương án có căn cứ từ số liệu của cả hai tuần.', 'Lưu câu trả lời, xem nhận xét rồi đọc tiếp nội dung bài.'],
        deliverable: 'Phương án đã chọn và số liệu làm căn cứ.',
        followUp: 'Trở lại câu trả lời ban đầu và bổ sung tỷ lệ chuyển đổi của từng tuần.'
      }
    },
    discoveries: [
      a.calculation('Tính tỷ lệ chuyển đổi', 'Dùng số liệu trong bảng ở mục 4.',
        [['Tỷ lệ chuyển đổi tuần 1', '%', 3, 0.05], ['Tỷ lệ chuyển đổi tuần 2', '%', 2, 0.05]],
        'Lấy số đơn chia số lượt xem rồi nhân 100: 60/2.000 = 3%; 42/2.100 = 2%.',
        'Mẫu số là số lượt xem của chính tuần đang tính.'),
      a.timeline('Sắp xếp trình tự kiểm tra', ['Ghi nhận số đơn giảm', 'So lượt xem giữa hai kỳ', 'Chọn khâu cần kiểm tra'],
        'Kết quả so lượt xem quyết định nên kiểm tra nguồn truy cập hay trang sản phẩm.',
        'Bước chọn khâu cần kiểm tra cần kết quả của bước nào?')
    ]
  }
};
