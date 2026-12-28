module.exports = {
  // Mỗi sơ đồ Mermaid trong nguồn cần [kiểu trình bày, tiêu đề], theo đúng thứ tự xuất hiện.
  diagrams: {S01_L01: [['technique-tree', 'Chọn khâu kiểm tra khi số đơn giảm']]},
  // Hình tình huống đặt ngay sau bảng hoặc đoạn nguồn có chuỗi "after".
  cases: {
    S01_L01: {
      title: 'Lượt xem tăng, số đơn giảm', after: 'Tuần 2',
      lead: 'Tỷ lệ chuyển đổi của Gốm Mây trong tuần 1 và tuần 2.', file: 'gom_may_tuan.csv',
      body: ({bars, highlight}) => bars([['Tuần 1', 3, '3,0%'], ['Tuần 2', 2, '2,0%', 'green']], 5, '%') + highlight('Lượt xem tăng 5% · Số đơn giảm 30%')
    }
  },
  // Ảnh thao tác thật: xem mẫu khai báo trong README.md của bộ dựng.
  guides: []
};
