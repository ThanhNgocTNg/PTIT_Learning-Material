# \[QTKDS\] Feedback học liệu SSK102

## SESSION 01 – TỔNG QUAN VỀ MÁY TÍNH

### LESSON 1: TỔNG QUAN VỀ MÁY TÍNH

## Phần mở đầu chưa xác định đúng trọng tâm máy tính mà sinh viên cần học

Lesson có tên **“Tổng quan về máy tính”**, đối tượng người học của môn Tin học ứng dụng về cơ bản cần hiểu và sử dụng **máy tính cá nhân, đặc biệt là laptop/desktop**, để phục vụ các nội dung tiếp theo như soạn thảo văn bản, bảng tính, trình chiếu và làm việc trực tuyến\.

Tuy nhiên, bài đọc lại mở đầu bằng khái niệm rất rộng là **“Máy tính điện tử \(Electronic Computer\)”**, sau đó mở rộng từ điện thoại thông minh, máy tính xách tay cho tới siêu máy tính và máy chủ\. Laptop chỉ xuất hiện như một ví dụ trong toàn bộ tập hợp thiết bị tính toán chứ chưa trở thành đối tượng trung tâm của bài học\.

Về thuật ngữ, “máy tính điện tử” không hoàn toàn sai\. Tuy nhiên, cách dùng này trong học liệu hiện tại dễ khiến nội dung thiên về việc giải thích **“computer là một thiết bị tính toán như thế nào”** hơn là giúp sinh viên hiểu **“chiếc laptop đang sử dụng gồm những thành phần gì và chúng phối hợp với nhau ra sao”**\.

Ví dụ: minh họa IPSO sử dụng thao tác nhập `25` và `4`, CPU thực hiện `25 × 4 = 100`, lưu số `100` rồi hiển thị kết quả\. Ví dụ này đúng về mặt mô hình xử lý thông tin, nhưng về mặt sư phạm lại rất gần với cách giải thích hoạt động của máy tính cầm tay/calculator\. Sinh viên chưa nhìn thấy sự khác biệt về năng lực của một laptop: chạy hệ điều hành, nhiều ứng dụng, quản lý file, kết nối thiết bị, truy cập Internet, xử lý đồng thời nhiều loại dữ liệu và hỗ trợ công việc\.

Do đó, phần mở bài nên xác định rõ phạm vi ngay từ đầu:

> Trong học phần này, “máy tính” chủ yếu được tiếp cận dưới góc độ **máy tính cá nhân \(Personal Computer\), đặc biệt là laptop và desktop** – những thiết bị sinh viên sử dụng để học tập, xử lý tài liệu, dữ liệu, trình chiếu và cộng tác trực tuyến\.
> 
> 

Sau đó mới có thể mở rộng một câu rằng laptop, smartphone, server hay các hệ thống khác đều thuộc nhóm thiết bị tính toán và chia sẻ một số nguyên lý xử lý dữ liệu chung\.

Như vậy, bài học sẽ đi từ **thiết bị sinh viên đang sử dụng** ra **khái niệm tổng quát**, thay vì đi từ một định nghĩa rất rộng rồi mới cố quay lại laptop\.

---

## Ví dụ IPSO chưa đại diện tốt cho hoạt động thực tế trên laptop

Mô hình Input – Processing – Storage – Output là phù hợp để giới thiệu nguyên lý cơ bản\. Vấn đề nằm ở ví dụ đang sử dụng\.

Ví dụ `25 × 4 = 100` chủ yếu minh họa khả năng tính toán số học\. Nó làm nổi bật CPU và ALU nhưng chưa cho thấy laptop là một hệ thống phục vụ nhiều hoạt động ứng dụng\.

Nên thay bằng một tình huống xuyên suốt gần với môn học hơn\.

Ví dụ: **Sinh viên soạn một báo cáo trên laptop\.**

Người dùng nhập nội dung bằng bàn phím và touchpad → ứng dụng soạn thảo và hệ điều hành xử lý thao tác → dữ liệu đang làm việc được giữ trong RAM → tài liệu được lưu vào SSD hoặc cloud → nội dung được hiển thị trên màn hình và có thể xuất thành PDF\.

Ví dụ này vẫn giải thích được Input – Processing – Storage – Output nhưng đồng thời kết nối trực tiếp với Session 02 về soạn thảo văn bản\.

---

## Nội dung đang thiên quá nhiều về kiến trúc máy tính, chưa phù hợp hoàn toàn với “Tin học ứng dụng”

Lesson hiện dành khá nhiều dung lượng cho CPU, trong đó đi vào **ALU, CU, Registers, Cache L1/L2/L3, Fetch – Decode – Execute – Store, GHz, Core và Thread**\. Những kiến thức này không sai về định hướng khoa học máy tính, nhưng mức độ chi tiết hiện tại gần với nội dung của **Computer Fundamentals/Computer Organization** hơn là một học phần Tin học ứng dụng dành cho sinh viên quản trị kinh doanh\.

Trong khi đó, những kiến thức người học sẽ sử dụng thường xuyên lại chưa được triển khai tương xứng, đặc biệt là:

**Phần mềm là gì? Hệ điều hành làm gì? Ứng dụng khác hệ điều hành như thế nào? File và folder được tổ chức ra sao? Cài đặt/gỡ ứng dụng thế nào? Kiểm tra dung lượng ổ đĩa ở đâu? Khi phần mềm treo thì xử lý thế nào?**

Đáng chú ý, ngay phần giới thiệu Session 01 trên website xác định mục tiêu là nắm **“phần cứng, phần mềm, hệ điều hành, mạng máy tính và trình duyệt web”**, nhưng Lesson 1 gần như chỉ triển khai phần cứng; “hệ điều hành” và “phần mềm” chủ yếu chỉ được nhắc thoáng qua trong các ví dụ\.

Nếu đây là môn Tin học ứng dụng thì tỷ trọng nên chuyển từ:

**Kiến trúc bên trong CPU**

sang:

**Thiết bị → Phần cứng → Hệ điều hành → Phần mềm → File/Dữ liệu → Cách sử dụng và xử lý vấn đề cơ bản\.**

Cách tiếp cận này cũng gần hơn với những chuẩn năng lực số ứng dụng như ICDL Computer \& Online Essentials, trong đó phần nền tảng tập trung vào hardware, software, quản lý file và ứng dụng, storage, network và an toàn khi sử dụng thiết bị\.

Không cần bỏ hoàn toàn ALU, CU hoặc Cache, nhưng chỉ cần giải thích ngắn rằng CPU thực thi lệnh, bên trong có các thành phần hỗ trợ tính toán và điều khiển\. Registers, chi tiết L1/L2/L3 hay Machine Cycle có thể giảm mạnh hoặc chuyển thành nội dung đọc thêm\.

---

## Phần “Dữ liệu và thông tin” đúng nhưng ví dụ chưa gắn với bối cảnh môn học

Phân biệt Data và Information là cần thiết, đặc biệt vì sinh viên sau này sẽ làm việc với Google Sheets và các công cụ phân tích dữ liệu\.

Tuy nhiên, ví dụ hiện tại sử dụng:

`38.5` → “Thân nhiệt bệnh nhân là 38\.5°C – đang sốt nhẹ”\.

Ví dụ không sai nhưng khá tách khỏi bối cảnh của môn Tin học ứng dụng và ngành quản trị kinh doanh\.

Có thể thay bằng:

`125.000.000` → dữ liệu\.

“Doanh thu tháng 8 đạt 125 triệu đồng, tăng 15% so với tháng 7” → thông tin\.

Hoặc:

`8.5` → dữ liệu\.

“Điểm trung bình môn của sinh viên là 8,5 và đạt mức Giỏi” → thông tin\.

Những ví dụ này vừa giải thích đúng khái niệm vừa tạo cầu nối tới bảng tính, dữ liệu và báo cáo\.

---

## Phần phần cứng cần cơ cấu lại theo góc nhìn của người sử dụng laptop

Danh sách Input – CPU – Memory/Storage – Output hiện khá đầy đủ nhưng đang được mô tả chủ yếu theo cấu trúc của một hệ thống máy tính nói chung\.

Nếu trọng tâm là laptop/PC, nên bắt đầu từ chính thiết bị mà sinh viên nhìn thấy và sử dụng\.

Ví dụ:

**CPU:** xử lý các lệnh và tính toán\.

**RAM:** nơi dữ liệu và ứng dụng đang chạy được giữ tạm thời\.

**SSD/HDD:** nơi lưu hệ điều hành, phần mềm và file lâu dài\.

**GPU:** xử lý đồ họa và hỗ trợ một số tác vụ tính toán\.

**Màn hình, bàn phím, touchpad, webcam, microphone, loa:** các thành phần vào/ra thường được tích hợp sẵn trên laptop\.

**Cổng kết nối:** USB\-A/USB\-C, HDMI và cổng âm thanh giúp laptop kết nối thiết bị ngoài\.

Cách này trực quan hơn so với việc liệt kê scanner, máy quét mã vạch, máy in hoặc projector ngay từ đầu\.

Một số thiết bị trên vẫn có thể được giới thiệu, nhưng nên đặt ở nhóm **thiết bị ngoại vi**, thay vì chiếm tỷ trọng tương đương với những thành phần sinh viên sử dụng hàng ngày trên laptop\.

**Đặc biệt: Google Drive và OneDrive hiện đang được đặt trong nhóm “các thiết bị lưu trữ di động” cùng USB và thẻ nhớ**\. Cloud storage không phải thiết bị lưu trữ di động mà là **dịch vụ lưu trữ trực tuyến**\. Nội dung này cần tách thành một nhóm riêng\.

---

## Phần đơn vị lưu trữ có lỗi kiến thức

Bài hiện giải thích rằng vì máy tính dùng hệ nhị phân nên:

`1 KB = 1024 Bytes`

`1 MB = 1024 KB`

`1 GB = 1024 MB`\.

Cách viết này chưa chuẩn về ký hiệu hiện đại\. Nếu dùng 1024 thì nên phân biệt **KiB, MiB, GiB**; còn kB/MB/GB theo hệ SI sử dụng cơ số 1000\.

Nếu mục tiêu của môn chỉ là giúp sinh viên hiểu dung lượng file, có thể tránh đi quá sâu vào tranh luận chuẩn đơn vị và chỉ cần giúp sinh viên hình dung:

Byte \< KB \< MB \< GB \< TB

và liên hệ với các tình huống như: một file Word thường nhỏ hơn một video; ảnh độ phân giải cao tốn nhiều dung lượng hơn ảnh nén; ổ 512 GB lưu được nhiều dữ liệu hơn ổ 256 GB\.

Dòng “1 Byte ≈ 1 ký tự” cũng cần được làm rõ\. Điều này có thể phù hợp với một số ký tự ASCII, nhưng không phải nguyên tắc chung đối với Unicode và tiếng Việt\.

Ngoài ra, ví dụ **“1 bit = một bóng bán dẫn bật/tắt”** cũng đang đơn giản hóa quá mức\. Bit là đơn vị thông tin logic chứ không nên đồng nhất trực tiếp với một transistor vật lý\.

---

## Phần “gõ phím H” đang quá kỹ thuật và một số bước được mô tả chưa chính xác

Mục 3\.1 giải thích rất chi tiết chuyện gì xảy ra khi người dùng gõ chữ H: bàn phím gửi scan code, CPU đối chiếu Unicode, RAM lưu ký tự, GPU kết xuất chữ và khi `Ctrl + S` thì hệ điều hành sao chép toàn bộ file từ RAM xuống SSD\.

Đây là phần có ý tưởng tốt nhưng cách triển khai hiện tại có hai vấn đề\.

Thứ nhất, nó quá chi tiết so với năng lực đầu ra của môn Tin học ứng dụng\.

Thứ hai, việc mô tả quá chi tiết nhưng giản lược nhiều lớp phần mềm khiến mô hình trở nên không hoàn toàn chính xác\. Trong thực tế còn có hệ điều hành, driver, ứng dụng, hệ thống nhập liệu, text rendering và cơ chế lưu file; CPU không đơn giản “đối chiếu Unicode” rồi ra lệnh GPU vẽ chữ theo tuyến tính như mô tả hiện tại\.

Tương tự, `Ctrl + S` không nên được giải thích là **“sao chép toàn bộ tệp từ RAM xuống chip SSD”** trong mọi trường hợp\. Cách ứng dụng ghi file phụ thuộc vào phần mềm, hệ điều hành, filesystem và cơ chế cache\.

Với sinh viên không chuyên, cách diễn đạt đơn giản nhưng chính xác hơn sẽ hiệu quả:

> Khi người dùng nhập nội dung, bàn phím gửi tín hiệu tới hệ thống\. Hệ điều hành và ứng dụng xử lý thao tác, dữ liệu đang làm việc được giữ trong bộ nhớ, nội dung được hiển thị trên màn hình\. Khi tài liệu được lưu, những thay đổi được ghi xuống thiết bị lưu trữ hoặc dịch vụ cloud\.
> 
> 

Như vậy vừa đúng mục tiêu vừa tránh tạo “kiến thức giả chính xác”\.

---

## Phần điểm nghẽn có tính ứng dụng tốt nhưng đang biến thành tư vấn mua máy cụ thể

Phân tích trường hợp CPU mạnh nhưng chỉ có 4 GB RAM và HDD là một trong những nội dung thực tế tốt nhất của Lesson\. Nó giúp sinh viên hiểu rằng hiệu năng máy tính phụ thuộc vào nhiều thành phần chứ không chỉ CPU\.

Tuy nhiên, kết luận:

> “i5 \+ 16 GB RAM \+ SSD 512 GB sẽ hiệu quả hơn rất nhiều…”
> 
> 

và khuyến nghị **“ưu tiên tối thiểu 16 GB RAM”** đang hơi giống tư vấn cấu hình mua laptop tại một thời điểm cụ thể\.

Thông số phần cứng thay đổi nhanh theo thời gian và phụ thuộc nhu cầu\.

Nên chuyển trọng tâm thành nguyên tắc:

**Nhu cầu nhẹ:** trình duyệt, văn bản, học trực tuyến\.

**Nhu cầu trung bình:** nhiều tab, bảng tính lớn, họp trực tuyến, đa nhiệm\.

**Nhu cầu nặng:** xử lý video, dữ liệu lớn, đồ họa hoặc các phần mềm chuyên dụng\.

Sau đó giải thích người dùng cần cân đối CPU, RAM, storage và GPU theo nhu cầu\.

Cách này giúp học liệu có tuổi thọ lâu hơn và hình thành năng lực lựa chọn thiết bị thay vì ghi nhớ một cấu hình\.

---

## Phần Do/Don't có tính thực hành nhưng đang lệch sang Windows và máy offline

Các phím `Ctrl + Shift + Esc`, `Windows + E`, `Windows + L`, `Windows + D` đều là kỹ năng Windows\. Nếu chương trình chính thức xác định sinh viên thực hành trên Windows thì không có vấn đề\. Nếu môn Tin học ứng dụng được thiết kế theo hướng platform\-independent hoặc có sinh viên sử dụng macOS, phần này cần ghi rõ **“Thao tác trên Windows”**\.

Tương tự, khuyến nghị “luôn nhấn Ctrl \+ S thường xuyên” phù hợp với ứng dụng desktop truyền thống nhưng các session sau lại chủ yếu sử dụng Google Docs, Google Sheets và nền tảng cloud có autosave\. Do đó, bài nên phân biệt:

**Ứng dụng offline:** cần chủ động lưu\.

**Ứng dụng cloud có autosave:** hệ thống thường tự lưu nhưng vẫn cần kiểm tra trạng thái đồng bộ và kết nối\.

Như vậy kiến thức Lesson 1 sẽ không mâu thuẫn với Session 02 và Session 04\.

---

## Thiếu phần mềm, hệ điều hành và quản lý file

Session 01 được mô tả là giúp người học nắm **phần cứng, phần mềm, hệ điều hành, mạng máy tính và trình duyệt web**, nhưng Lesson 1 gần như chỉ đi sâu vào phần cứng\.

Đối với sinh viên sử dụng laptop, cần có tối thiểu một phần ngắn giải thích:

**Phần cứng \(Hardware\):** những thành phần vật lý\.

**Hệ điều hành \(Operating System\):** Windows, macOS; quản lý phần cứng và cung cấp môi trường chạy ứng dụng\.

**Phần mềm ứng dụng:** Word, Chrome, Excel, Lark, Zoom\.\.\.

**File và Folder:** cách hệ điều hành tổ chức dữ liệu người dùng\.

**Local storage và cloud storage:** file nằm trên thiết bị khác với file đồng bộ/cloud như thế nào\.

Đây mới là nền tảng trực tiếp để chuyển sang Word/Docs, Sheets, Slides và Drive trong các session sau\.

Các chuẩn năng lực số ứng dụng hiện nay cũng đặt hardware đi cùng software, file/application management và storage thay vì tập trung quá sâu vào kiến trúc CPU\.

## Lesson 2: Mạng máy tính và trình duyệt web

- Phần lý thuyết mạng đang hơi sâu so với mục tiêu môn Tin học ứng dụng\. Nên rút gọn các nội dung IPv4/IPv6, DNS, HTTP/HTTPS theo hướng đủ để sinh viên hiểu quá trình truy cập Internet, không cần đi sâu kỹ thuật\.

- Cách mô tả IP là “địa chỉ duy nhất của mỗi thiết bị” chưa chính xác\. Nên sửa thành địa chỉ logic dùng để nhận diện thiết bị/giao diện mạng trong một phạm vi kết nối\.

- Cụm “IPv6 giải quyết triệt để vấn đề thiếu địa chỉ” mang tính tuyệt đối\. Nên đổi thành “IPv6 mở rộng rất lớn không gian địa chỉ so với IPv4”\.

- Phần HTTPS nên đơn giản hóa\. Không cần giải thích sâu cơ chế mã hóa; chỉ cần nêu HTTPS là HTTP được bảo vệ bằng TLS, giúp mã hóa dữ liệu và tăng độ an toàn khi truyền thông tin\.

- Nên làm rõ hơn sự khác nhau giữa Internet, Wi\-Fi, trình duyệt web và công cụ tìm kiếm, vì đây là những khái niệm sinh viên thường nhầm lẫn trong thực tế\.

- Phần trình duyệt nên tăng nội dung ứng dụng như kiểm tra URL, nhận diện website giả mạo, quản lý download/upload, mật khẩu và xử lý lỗi trình duyệt cơ bản\.

- Phần Incognito cần nhấn mạnh rõ rằng chế độ này không làm người dùng ẩn danh hoàn toàn trên Internet\.

- Không nên khuyến nghị xóa cache thường xuyên như một cách tối ưu trình duyệt; chỉ nên hướng dẫn xóa khi xử lý lỗi hiển thị, dữ liệu cũ hoặc có nhu cầu về quyền riêng tư\.

# SESSION 02 – SOẠN THẢO VĂN BẢN

## Lesson 1 – Soạn thảo văn bản với Google Docs

Phần mở đầu hiện đang nhấn mạnh khá nhiều những hạn chế của phương thức soạn thảo trên Microsoft Word để làm nổi bật lợi ích của Google Docs\. Cách tiếp cận này chưa phản ánh đầy đủ bối cảnh sử dụng hiện nay, khi Microsoft Word cũng hỗ trợ AutoSave, AutoRecover và lưu trữ trực tuyến thông qua OneDrive hoặc SharePoint\. Nên điều chỉnh phần dẫn nhập theo hướng **so sánh giữa phương thức soạn thảo cục bộ và soạn thảo trên nền tảng đám mây**, từ đó làm rõ đặc điểm cộng tác trực tuyến của Google Docs\.

Một số nhận định về khả năng tự động lưu của Google Docs đang được diễn đạt theo hướng tuyệt đối, chẳng hạn việc dữ liệu luôn được lưu ngay lập tức hoặc người dùng không còn nguy cơ mất nội dung\. Nên điều chỉnh thành cách diễn đạt có tính điều kiện hơn, nhấn mạnh rằng cơ chế tự động lưu giúp **giảm nguy cơ mất dữ liệu và hỗ trợ quản lý phiên bản**, nhưng hiệu quả vẫn phụ thuộc vào trạng thái kết nối, tài khoản và quá trình đồng bộ\.

Chưa nêu được sản phẩm Google phải có Internet mới có thể mở và sử dụng\.

Tên công cụ cần được chuẩn hóa thành **Google Docs** thay vì “Google Doc” để thống nhất với tên sản phẩm chính thức và cách sử dụng trong toàn bộ học liệu\.

Phần thiết lập khổ giấy, căn lề, font chữ và căn chỉnh đoạn văn hiện đang trình bày một số thông số như những tiêu chuẩn áp dụng chung\. Nội dung này nên phân biệt rõ giữa **quy định đối với văn bản hành chính, yêu cầu trình bày học thuật và quy chuẩn riêng của từng đơn vị đào tạo**\. Các giá trị về margin, font hoặc alignment có thể được trình bày dưới dạng khuyến nghị của học phần thay vì quy tắc mang tính phổ quát\.

Nội dung về Times New Roman cũng cần điều chỉnh\. Đây là font được sử dụng phổ biến trong nhiều văn bản hành chính và học thuật, nhưng không phải yêu cầu bắt buộc trong mọi trường hợp\. Nên hướng người học đến nguyên tắc **tuân thủ template hoặc quy định của cơ quan, tổ chức hoặc cơ sở đào tạo**\.

Tương tự, việc sử dụng Justify cho toàn bộ phần thân bài không nên được trình bày như một yêu cầu chung\. Căn đều hai bên phù hợp với một số loại tài liệu in, trong khi căn trái có thể phù hợp hơn đối với nhiều tài liệu số\. Nội dung nên hướng tới **lựa chọn hình thức căn chỉnh phù hợp với mục đích và loại tài liệu**\.

Lesson hiện chưa làm rõ sự khác nhau giữa chế độ **Pages và Pageless** của Google Docs\. Trong khi các nội dung về căn lề, header, footer, số trang và page break đều phụ thuộc đáng kể vào chế độ tài liệu, việc bổ sung nội dung này ngay từ đầu sẽ giúp người học hiểu đúng bối cảnh sử dụng các tính năng\.

Không sử dụng cụm Một Lá "Đơn Xin Nghỉ Học" Chuẩn Thể Thức

Ví dụ “Đơn xin nghỉ học” phù hợp để minh họa các thao tác soạn thảo cơ bản, nhưng nội dung thực hành hiện thiên nhiều về văn bản hành chính\. Nên bổ sung thêm các dạng tài liệu gần với môi trường học tập và nghề nghiệp của sinh viên Quản trị kinh doanh như **biên bản họp, memo nội bộ, proposal, báo cáo ngắn hoặc báo cáo thực tập**\.

Phần xuất tài liệu sang PDF nên điều chỉnh theo hướng nhấn mạnh **khả năng duy trì bố cục ổn định hơn khi chia sẻ**, thay vì khẳng định bố cục luôn được giữ nguyên hoàn toàn trong mọi trường hợp\.

Nội dung Voice Typing nên bổ sung lưu ý về việc kiểm tra lại văn bản sau khi chuyển đổi từ giọng nói sang chữ, do độ chính xác có thể thay đổi theo chất lượng microphone, môi trường âm thanh, giọng nói và ngôn ngữ sử dụng\.

Về cấu trúc nội dung, Lesson 1 đang bao gồm khá nhiều kiến thức định dạng chi tiết như font, paragraph spacing, alignment và page break, dẫn đến sự giao thoa với Lesson 2\. Nên giới hạn Lesson 1 vào **làm quen giao diện, tạo và lưu tài liệu, nhập – chỉnh sửa văn bản, thiết lập trang cơ bản và xuất tài liệu**, sau đó chuyển các nội dung định dạng và tổ chức tài liệu nâng cao sang Lesson 2\.

---

## Lesson 2 – Các tính năng cơ bản trong Google Docs

Nội dung Lesson 2 hiện có mức độ trùng lặp tương đối lớn với Lesson 1, đặc biệt ở các phần font chữ, cỡ chữ, căn lề, line spacing, paragraph spacing và page break\. Điều này làm giảm sự phân hóa về mục tiêu giữa hai lesson\.

Nên tái cấu trúc Lesson 2 theo hướng tập trung vào **tổ chức và hoàn thiện tài liệu**, gồm Styles, Heading, hình ảnh, bảng, header/footer, số trang, mục lục và các thành phần của một tài liệu dài\. Khi đó Lesson 1 tập trung vào thao tác cơ bản, còn Lesson 2 phát triển năng lực xây dựng tài liệu có cấu trúc\.

Một số thông số về cỡ chữ, khoảng cách dòng và khoảng cách đoạn hiện được trình bày như “chuẩn” chung\. Nên chuyển thành **mức tham khảo hoặc khuyến nghị của học phần**, đồng thời nhấn mạnh rằng định dạng cuối cùng cần tuân theo yêu cầu của từng loại tài liệu\.

Phần xử lý hình ảnh nên ưu tiên giải thích nguyên tắc **giữ đúng tỷ lệ, đảm bảo chất lượng và lựa chọn cách bố trí phù hợp với văn bản** thay vì tập trung vào một tổ hợp phím cụ thể\. Cách tiếp cận này có tính ổn định cao hơn khi giao diện hoặc hành vi của phần mềm thay đổi\.

Nhận định rằng hình ảnh ở chế độ “In line with text” sẽ không thay đổi vị trí cần được diễn đạt chính xác hơn\. Chế độ này giúp hình ảnh gắn với dòng văn bản và thường ổn định hơn trong quá trình chỉnh sửa, nhưng bố cục vẫn có thể thay đổi khi nội dung, kích thước hình hoặc thiết lập trang thay đổi\.

Phần bảng cần bổ sung sự khác nhau giữa cách hiển thị trong **Pages và Pageless**, đặc biệt với chức năng lặp hàng tiêu đề hoặc ghim hàng tiêu đề khi cuộn tài liệu\.

Phần Heading và Table of Contents là nội dung phù hợp nhưng nên nhấn mạnh rõ hơn **vai trò cấu trúc của Styles**\. Heading không chỉ phục vụ định dạng tiêu đề mà còn tạo hệ thống phân cấp nội dung, hỗ trợ điều hướng và tạo mục lục tự động\. Đây nên được xác định là kiến thức trọng tâm của Lesson 2\.

Nội dung về mục lục cũng cần lưu ý rằng cách hiển thị số trang phụ thuộc vào chế độ Pages\. Không nên mô tả tính năng theo hướng một thao tác luôn tạo ra kết quả giống nhau trong mọi chế độ tài liệu\.

Có thể bổ sung **Header, Footer, Page Number và Section Break** vào Lesson 2 để đảm bảo sự liên kết với bài thực hành ở Session tiếp theo\. Hiện một số kỹ năng này xuất hiện trong yêu cầu thực hành nhưng chưa được trình bày tương xứng trong phần lý thuyết\.

Các phím tắt cũng chỉ đang thực hiện phù hợp vs hệ điều hành Windows\.

---

## Lesson 3 – Soạn thảo văn bản trực tuyến với Lark Docs

Nội dung Lesson 3 hiện chưa thống nhất với tên bài\. Lesson được xác định là **Lark Docs**, nhưng phần nội dung chủ yếu trình bày các chức năng và thuật ngữ của Google Docs như Viewer, Commenter, Editor, Suggesting và Version History\.

Đây là nội dung cần ưu tiên điều chỉnh để đảm bảo sự thống nhất giữa **Program Map – tên Lesson – nội dung lý thuyết – bài thực hành**\.

Nếu mục tiêu của Lesson là giới thiệu Lark Docs, nội dung nên được xây dựng lại theo đặc điểm của nền tảng này, tập trung vào:

**Tạo và quản lý tài liệu → cộng tác thời gian thực → comment và @mention → phân quyền → lịch sử chỉnh sửa → kết nối tài liệu với các công cụ khác trong hệ sinh thái Lark\.**

Việc triển khai theo hướng này sẽ giúp Lesson 3 tạo ra giá trị mới, thay vì lặp lại các tính năng cộng tác đã xuất hiện trong Google Docs\.

Phần phân quyền nên được trình bày theo nguyên tắc **cấp quyền phù hợp với nhu cầu sử dụng và phạm vi trách nhiệm**\. Không nên mặc định một chế độ chia sẻ cụ thể cho mọi tình huống, bởi yêu cầu đối với tài liệu nội bộ, tài liệu công khai và tài liệu cộng tác có thể khác nhau\.

Các nội dung liên quan đến việc hạn chế download, copy hoặc print cũng nên được mô tả đúng phạm vi chức năng\. Đây là các biện pháp hỗ trợ kiểm soát hành động của người dùng trong nền tảng, nhưng không nên được trình bày như một cơ chế bảo vệ tuyệt đối khỏi việc chia sẻ lại thông tin\.

Phần chỉnh sửa theo chế độ Suggesting hiện mang tính đặc thù của Google Docs\. Nếu Lesson chuyển sang Lark Docs thì cần sử dụng chức năng tương ứng của Lark; nếu giữ lại như một kiến thức so sánh, cần ghi rõ đây là ví dụ từ Google Docs\.

Nội dung Version History nên được diễn đạt theo hướng **cho phép theo dõi và khôi phục các phiên bản trước của tài liệu**, không cần mô tả chi tiết tần suất hệ thống ghi nhận thay đổi nếu không có tài liệu kỹ thuật xác nhận\.

Tài liệu tham khảo của Lesson 3 cũng cần rà soát lại để phù hợp với nền tảng đang được giảng dạy\. Nếu nội dung chuyển sang Lark Docs thì nên sử dụng thêm tài liệu chính thức của Lark\. Một số nguồn hiện tại cũng cần kiểm tra lại tên tài liệu và nội dung trích dẫn để đảm bảo khả năng truy xuất và tính chính xác học thuật\.



# SESSION 03 – THỰC HÀNH SOẠN THẢO VÀ ĐỊNH DẠNG VĂN BẢN

### Cần làm rõ đầu vào và sản phẩm mẫu của bài thực hành

Tên bài là **“Thực hành soạn thảo và định dạng văn bản theo mẫu”**, đồng thời bối cảnh cho biết sinh viên nhận một tệp văn bản thô để chuẩn hóa\. Tuy nhiên, trên học liệu hiện chưa thể hiện rõ tệp nguồn và mẫu kết quả mong đợi đi kèm bài tập\.

Nếu yêu cầu là “theo mẫu”, cần cung cấp tối thiểu:

- Tệp văn bản thô để sinh viên xử lý\.

- Mẫu hoặc hình ảnh thể hiện kết quả mong đợi\.

- Quy định rõ phạm vi nội dung sinh viên được phép thay đổi và nội dung phải giữ nguyên\.

Nếu không có tài liệu đầu vào thống nhất, việc đánh giá sản phẩm giữa các sinh viên sẽ khó đảm bảo tính nhất quán\.

---

### Cần thống nhất nền tảng thực hành

Bài tập cho phép thực hiện trên **Google Docs hoặc Microsoft Word**, nhưng phần hướng dẫn thao tác lại chủ yếu sử dụng menu, thuật ngữ và phím tắt của Google Docs, chẳng hạn Pin header row, Share, Commenter và Viewer\.

Hai nền tảng có nhiều chức năng tương đương nhưng cách triển khai không hoàn toàn giống nhau\. Vì vậy, nên lựa chọn một trong hai hướng:

**Hướng 1:** quy định Google Docs là nền tảng thực hành chính\.

**Hướng 2:** tiếp tục cho phép cả Word và Google Docs nhưng tách hướng dẫn thao tác tương ứng cho từng nền tảng\.

Việc sử dụng chung một bộ hướng dẫn cho hai công cụ có thể khiến sinh viên gặp khó khăn khi không tìm thấy đúng tên chức năng\.

---

### Một số yêu cầu thực hành chưa được chuẩn bị đầy đủ trong Session 02

Session 03 yêu cầu sinh viên thực hiện **Header, Footer, đánh số trang, Different first page và lặp lại hàng tiêu đề của bảng**\. Tuy nhiên, các nội dung này chưa được triển khai tương xứng trong phần lý thuyết Session 02\.

Nếu các kỹ năng này được sử dụng để đánh giá, cần đảm bảo chúng đã được giới thiệu và thực hành trước đó\.

Có thể bổ sung vào Lesson 2 của Session 02 các nội dung:

**Header/Footer → Page Number → Different First Page → Table Header → quản lý tài liệu nhiều trang\.**

Như vậy sẽ đảm bảo tính liên kết:

**Lý thuyết → Hướng dẫn → Thực hành → Đánh giá\.**

---

### Cần quy định rõ tài liệu phải ở chế độ Pages

Bài thực hành yêu cầu căn trang, ngắt trang, mục lục có số trang, Header, Footer và Page Number nhưng chưa quy định sinh viên phải sử dụng chế độ **Pages** trong Google Docs\.

Google Docs chỉ hỗ trợ header, footer và page number đầy đủ trong Pages format; các chức năng này không khả dụng tương tự trong Pageless\.

Do đó, nên bổ sung ngay đầu bài:

> **Thiết lập tài liệu ở chế độ Pages trước khi thực hiện các yêu cầu định dạng\.**
> 
> 

Điều này giúp tránh tình trạng sinh viên không tìm thấy chức năng theo hướng dẫn\.

---

### Yêu cầu về Heading nên hướng tới quản lý Styles thay vì định dạng từng tiêu đề

Hiện bài yêu cầu Heading 1 cỡ 16pt, Heading 2 cỡ 14pt và in đậm\. Cách này có thể khiến sinh viên hiểu Heading chủ yếu là một định dạng chữ\.

Nên chuyển trọng tâm sang việc **thiết lập và sử dụng Styles nhất quán**:

> Thiết lập định dạng cho Heading 1 và Heading 2, cập nhật Style tương ứng, sau đó áp dụng thống nhất cho toàn bộ tài liệu\.
> 
> 

Cách này phù hợp hơn với mục tiêu của bài vì Heading cần được hiểu như **cấu trúc tài liệu**, từ đó phục vụ Navigation và Table of Contents\.

---

### Một số thông số định dạng cần được xác định là quy chuẩn của bài tập

Các yêu cầu như Arial/Times New Roman, cỡ chữ 12–13pt, line spacing 1\.5, space after 6pt và căn đều hai bên hoàn toàn có thể sử dụng làm tiêu chuẩn đánh giá của bài thực hành\. Tuy nhiên, nên ghi rõ đây là **quy chuẩn định dạng của bài tập**, tránh tạo nhận thức rằng đây là tiêu chuẩn chung đối với mọi loại văn bản\.

Có thể diễn đạt:

> “Đối với bài thực hành này, tài liệu sử dụng các quy chuẩn định dạng sau…”
> 
> 

Cách này vừa tạo được tiêu chí thống nhất để chấm bài, vừa phù hợp về mặt học thuật\.

---

### Vị trí mục lục không nên cố định là “trang thứ hai”

Yêu cầu hiện tại quy định đặt mục lục tại **trang thứ hai, ngay sau trang bìa**\.

Nên quy định theo cấu trúc thay vì số trang:

> “Đặt mục lục ngay sau trang bìa và trước phần nội dung chính\.”
> 
> 

Nếu sau này mẫu tài liệu có thêm trang thông tin, lời mở đầu hoặc các thành phần khác thì quy định vẫn có thể sử dụng mà không phải chỉnh lại số trang\.

Đồng thời cần lưu ý mục lục có số trang phải thực hiện trong Pages format\.

---

### Phần bảng biểu cần phân biệt thao tác giữa Google Docs và Word

Yêu cầu **Pin header row** phù hợp với Google Docs; trong Pages format, Google Docs có thể lặp hàng tiêu đề ở đầu các trang khi bảng kéo dài qua nhiều trang\.

Trong Microsoft Word, chức năng tương ứng được triển khai theo cách khác\. Vì vậy, nếu tiếp tục cho phép sinh viên chọn Word hoặc Google Docs, nên mô tả yêu cầu dưới dạng kết quả:

> “Thiết lập để hàng tiêu đề của bảng được lặp lại khi bảng kéo dài sang trang tiếp theo\.”
> 
> 

Sau đó mới đưa hướng dẫn riêng cho từng công cụ\.

Cách viết này cũng giúp bài tập tập trung vào **năng lực cần đạt** thay vì một tên chức năng cụ thể\.

---

### Yêu cầu về hình ảnh cần bổ sung tiêu chí sử dụng nguồn

Bài hiện yêu cầu chèn một hình minh họa, căn chỉnh và có chú thích bên dưới\. Nên bổ sung yêu cầu về **nguồn hình ảnh **hoặc thông tin xuất xứ để hình thành thói quen sử dụng tài nguyên số có trách nhiệm\.

Có thể yêu cầu:

> “Hình ảnh phải phù hợp với nội dung, đảm bảo chất lượng hiển thị, có chú thích và ghi nguồn khi sử dụng tài nguyên từ bên ngoài\.”
> 
> 

Nếu muốn mở rộng yếu tố accessibility, có thể yêu cầu thêm Alt Text đối với hình ảnh có nội dung thông tin\.

---

### Hình thức nộp bài cần phù hợp với mục tiêu đánh giá định dạng

Hiện sinh viên có thể nộp **link Google Docs hoặc file ****`.docx`**\. Việc chuyển đổi giữa Google Docs và `.docx` có thể làm thay đổi một số chi tiết bố cục hoặc tính năng, trong khi chính bố cục lại là đối tượng được đánh giá\.

Nên cân nhắc yêu cầu hai sản phẩm:

**01 file có thể chỉnh sửa:** Google Docs hoặc `.docx`\.

**01 bản PDF:** dùng để xác nhận bố cục cuối cùng\.

Cách này giúp đánh giá được đồng thời **kỹ thuật xây dựng tài liệu** và **chất lượng sản phẩm hoàn thiện**\.

---

### Quyền chia sẻ khi nộp bài cần được thống nhất

Bài hiện cho phép chia sẻ cho giảng viên bằng quyền **Commenter hoặc Viewer**\. Hai quyền này phục vụ hai mục đích khác nhau\.

Nếu giảng viên chỉ cần đọc và chấm bài, Viewer là đủ\.

Nếu giảng viên cần nhận xét trực tiếp trên tài liệu, Commenter phù hợp hơn\.

Nên chọn một mức quyền thống nhất theo quy trình chấm bài thay vì để sinh viên tự lựa chọn\.



# SESSION 04 – LÀM VIỆC VỚI TRANG TÍNH

## Lesson 1 – Làm việc với Google Sheets

Tên bài hiện đang sử dụng **“Google Sheet”**; nên chuẩn hóa thành **“Google Sheets”**

Phần giới thiệu đang mô tả Google Sheets chủ yếu là công cụ dùng để làm việc với **con số, bảng biểu và tính toán tự động**\. Cách tiếp cận này còn tương đối hẹp\. Bảng tính không chỉ xử lý số mà còn được sử dụng để tổ chức dữ liệu dạng văn bản, ngày tháng, trạng thái, danh mục và nhiều loại thông tin có cấu trúc\. Nên mở rộng định nghĩa theo hướng: Google Sheets là công cụ dùng để **tổ chức, xử lý, tính toán và phân tích dữ liệu theo cấu trúc hàng \- cột**\.

Phần mở đầu và hướng dẫn thao tác sử dụng khá nhiều cách diễn đạt mang tính khẩu ngữ như “siêu nhanh”, “mới toanh”, “tấm lưới khổng lồ”, “trong tích tắc”\. Nên điều chỉnh sang cách diễn đạt trung tính để đảm bảo sự thống nhất với văn phong học liệu ở bậc đại học\.

Phần nhận diện kiểu dữ liệu hiện giải thích rằng Google Sheets “nhận biết loại dữ liệu dựa vào cách căn lề mặc định”\. Cách diễn đạt này có thể khiến người học hiểu rằng căn lề quyết định kiểu dữ liệu\. Thực tế, căn lề chỉ là một **dấu hiệu hiển thị mặc định** sau khi hệ thống đã nhận diện giá trị; người dùng vẫn có thể thay đổi căn lề thủ công mà không làm thay đổi kiểu dữ liệu\. Nên trình bày theo hướng: Google Sheets diễn giải dữ liệu dựa trên giá trị nhập, định dạng và thiết lập vùng; cách căn lề mặc định có thể hỗ trợ nhận biết sơ bộ loại dữ liệu\.

Nội dung về ngày tháng cần bổ sung yếu tố **Locale**\. Ví dụ `15/09/2026` không được diễn giải giống nhau trong mọi thiết lập vùng; Locale còn ảnh hưởng tới định dạng ngày, tiền tệ, dấu thập phân và cú pháp công thức\. Việc đưa nội dung này vào ngay từ Lesson 1 sẽ giúp sinh viên hiểu nguyên nhân của nhiều lỗi thường gặp khi nhập dữ liệu\.

Phần “chỉ những ô có kiểu số mới có thể cộng, trừ, nhân, chia” nên diễn đạt thận trọng hơn\. Một số phép toán có thể tự chuyển đổi chuỗi số trong những trường hợp nhất định, trong khi các hàm như `SUM` có thể bỏ qua dữ liệu dạng text\. Vì vậy, trọng tâm nên là **dữ liệu cần được lưu đúng kiểu số để phép tính và phân tích hoạt động ổn định**, thay vì đưa ra quy tắc tuyệt đối\.

Ví dụ `5 cái` được mô tả là sẽ khiến hàm tính tổng lập tức báo `#VALUE!` chưa hoàn toàn chính xác\. Với `SUM`, các chuỗi text trong vùng có thể bị bỏ qua thay vì luôn tạo lỗi\. Nên sửa thành: việc nhập số kèm chữ làm dữ liệu trở thành text và có thể khiến các phép tính, hàm tổng hợp hoặc phân tích không hoạt động như mong đợi\.

Lesson 1 hiện tập trung nhiều vào thao tác giao diện nhưng chưa nhấn mạnh đủ **nguyên tắc tổ chức dữ liệu**\. Đây là kiến thức nền quan trọng hơn đối với các lesson tiếp theo\. Nên bổ sung các nguyên tắc:

- Mỗi hàng đại diện cho một bản ghi\.

- Mỗi cột đại diện cho một thuộc tính\.

- Một cột nên chứa cùng một loại dữ liệu\.

- Hạn chế dòng trống trong vùng dữ liệu chính\.

- Không gộp ô trong vùng dữ liệu dùng để lọc và tính toán\.

- Tiêu đề cột cần rõ nghĩa và nhất quán\.

- Nên có mã định danh khi quản lý đối tượng\.

Việc bổ sung phần này sẽ giúp sinh viên hiểu bảng tính dưới góc độ **quản lý dữ liệu**, thay vì chỉ là một công cụ nhập số và định dạng bảng\.

Dạng bảng bị lỗi

---

## Lesson 2 – Các tính năng cơ bản trong Google Sheets

Lesson 2 hiện dành khá nhiều dung lượng cho đường viền, màu nền và màu xen kẽ\. Các nội dung này có giá trị về khả năng đọc nhưng tỷ trọng đang cao so với những kỹ năng quản lý dữ liệu quan trọng hơn\.

Nên giảm trọng tâm từ “trang trí bảng tính” sang **trình bày dữ liệu có cấu trúc và hỗ trợ đọc hiểu**, bao gồm number format, freeze, sort, filter, wrap text, conditional formatting và data validation\.

Đặc biệt, **Conditional Formatting và Data Validation chưa được dạy trong Session 04 nhưng lại xuất hiện trực tiếp trong yêu cầu thực hành Session 05**\. Session 05 yêu cầu sinh viên thiết lập dropdown cho mã phòng ban và định dạng có điều kiện đối với tiền thưởng, trong khi phần lý thuyết hiện chưa chuẩn bị hai kỹ năng này\.

Do đó, nên bổ sung vào Lesson 2:

**Data Validation / Dropdown:** giúp chuẩn hóa dữ liệu đầu vào và giảm sai lệch do nhập tự do\.

**Conditional Formatting:** giúp nhận diện nhanh các giá trị hoặc trạng thái theo điều kiện\.

Đây là hai tính năng có giá trị ứng dụng cao hơn việc tập trung nhiều vào kẻ đường viền hoặc chọn màu\.

Nội dung “luôn chọn toàn bộ bảng khi sắp xếp” cần được diễn đạt theo nguyên tắc **bảo toàn tính toàn vẹn của bản ghi**\. Điểm quan trọng không phải là thao tác chọn bảng, mà là đảm bảo các giá trị trong cùng một hàng luôn di chuyển cùng nhau khi sort\. Cách giải thích này giúp sinh viên hiểu bản chất của dữ liệu thay vì chỉ ghi nhớ thao tác\.

Phần phím tắt đang ghi `Ctrl + Shift + R` là thao tác bật/tắt bộ lọc\. Nội dung này cần kiểm tra và điều chỉnh\. Danh sách phím tắt chính thức của Google Sheets không xác định tổ hợp này là lệnh bật/tắt filter; tài liệu Google nêu `Ctrl + Alt + R` cho việc mở menu bộ lọc trong một số bối cảnh\.

Mô tả về màu sắc như “màu nhẹ nhàng, lịch sự” hoặc “tránh màu đỏ chói, vàng rực” nên được chuyển từ đánh giá cảm tính sang nguyên tắc thiết kế: **đảm bảo độ tương phản, nhất quán và không sử dụng màu sắc làm phương tiện duy nhất để truyền tải thông tin**\.

Session 04 được mô tả ở phần tổng quan là bao gồm **biểu đồ**, nhưng toàn bộ bốn lesson hiện chưa có nội dung hướng dẫn biểu đồ trong Google Sheets\. Nếu biểu đồ là một learning outcome của session thì cần bổ sung nội dung cơ bản về:

- Chọn dữ liệu phù hợp\.

- Biểu đồ cột để so sánh\.

- Biểu đồ đường cho xu hướng thời gian\.

- Biểu đồ tròn khi thể hiện cơ cấu đơn giản\.

- Tiêu đề, nhãn dữ liệu và cách tránh trực quan hóa gây hiểu nhầm\.

Nếu biểu đồ không thuộc phạm vi Session 04 thì cần điều chỉnh lại mô tả tổng quan của session để tránh sai lệch giữa mục tiêu và nội dung\.

---

## Lesson 3 – Các hàm tính toán cơ bản trong Google Sheets

Phần mở đầu sử dụng các cụm như “phép màu”, “sức mạnh kỳ diệu”, “thần tốc”, “kết quả nhảy ra”\. Nên chuyển sang ngôn ngữ học thuật hơn, tập trung vào khái niệm **tự động hóa tính toán bằng công thức và hàm**\.

Bài cần phân biệt rõ hơn giữa **công thức \(formula\)** và **hàm \(function\)**\. Hiện hai khái niệm được nhắc cùng nhau nhưng chưa được giải thích đầy đủ\. Nên xác định:

- Công thức là biểu thức do người dùng xây dựng\.

- Hàm là công thức được phần mềm định nghĩa sẵn để thực hiện một nhiệm vụ cụ thể\.

Phần phép nhân hiện có lỗi hiển thị cú pháp trong học liệu, ví dụ `=B2 `` C2` thay vì `=B2*C2`; các ví dụ ở phần tham chiếu ô cũng xuất hiện lỗi tương tự\. Đây là nội dung cần rà soát trực tiếp vì có thể khiến sinh viên sao chép sai cú pháp\.

Trình tự kiến thức nên được điều chỉnh\. **Tham chiếu tương đối và tham chiếu tuyệt đối hiện được giới thiệu sau VLOOKUP**, trong khi ví dụ VLOOKUP trước đó đã yêu cầu người học sử dụng `$G`$2:$`I$10`\.

Mạch phù hợp hơn là:

**Công thức → tham chiếu tương đối → sao chép công thức → tham chiếu tuyệt đối → hàm cơ bản → IF → hàm tra cứu\.**

Như vậy người học hiểu ký hiệu `$` trước khi phải sử dụng nó trong VLOOKUP\.

Phần VLOOKUP đang yêu cầu “phải bấm F4” để cố định dải ô\. Nên diễn đạt là **có thể sử dụng F4 để chuyển đổi kiểu tham chiếu**, bởi F4 không phải phương pháp duy nhất và trên một số laptop có thể cần kết hợp phím Fn\.

Đối số cuối của VLOOKUP hiện được mô tả là “luôn điền 0 để tìm chính xác 100%”\. Cách diễn đạt này nên điều chỉnh\. `0` hoặc `FALSE` yêu cầu **exact match**, nhưng không đảm bảo dữ liệu đầu vào hay kết quả nghiệp vụ “chính xác 100%”; khi không tìm thấy kết quả khớp, VLOOKUP trả về `#N/A`\. Google cũng khuyến nghị dùng `FALSE` khi muốn tìm kết quả khớp chính xác\.

Có thể sử dụng `FALSE` trong ví dụ thay vì `0` để cú pháp dễ đọc hơn:

`=VLOOKUP(A2,$G`$2:$`I$10,2,FALSE)`

Lesson được đặt tên là **“Các hàm tính toán cơ bản”**, nhưng nội dung đã bao gồm VLOOKUP và tham chiếu tuyệt đối, là bước cao hơn nhóm hàm SUM/AVERAGE/MIN/MAX/COUNT\. Nên cân nhắc đổi tên thành:

**“Công thức và các hàm cơ bản trong Google Sheets”**

hoặc

**“Công thức, hàm cơ bản và hàm tra cứu”**

để phản ánh đúng phạm vi bài học\.

Ngoài ra, với đối tượng sinh viên Quản trị kinh doanh, các hàm **COUNTIF và SUMIF** có tính ứng dụng cao trong thống kê theo điều kiện và có thể phù hợp hơn với nhóm kiến thức cơ bản trước khi đi sâu vào tra cứu\. Có thể cân nhắc bổ sung nếu thời lượng cho phép\.

---

## Lesson 4 – Các nền tảng làm việc trực tuyến \(Lark Sheet\)

Tên lesson xác định **Lark Sheet**, nhưng nội dung thực tế gần như toàn bộ là hướng dẫn Google Sheets: Protected Ranges, Filter Views, Show Edit History, Comment và Version History\.

Cần thống nhất lại giữa **tên lesson và nội dung thực tế**\.

Nếu mục tiêu là dạy Lark Sheets, bài nên chuyển sang:

- Tổng quan Lark Sheets\.

- Cộng tác thời gian thực\.

- Chia sẻ và phân quyền\.

- Comments/@mentions\.

- Lịch sử chỉnh sửa\.

- Làm việc với Sheets trong hệ sinh thái Lark\.

- So sánh ngắn cách thực hiện các nhiệm vụ tương đương giữa Google Sheets và Lark Sheets\.

Nếu mục tiêu thực tế là tiếp tục dạy tính năng cộng tác nâng cao của Google Sheets thì nên đổi tên lesson thành:

**“Cộng tác và bảo vệ dữ liệu trong Google Sheets”\.**

Phần Protected Ranges hiện được diễn đạt theo hướng “khóa bảo vệ dữ liệu”\. Cần làm rõ rằng tính năng này **hạn chế quyền chỉnh sửa**, không phải cơ chế bảo mật dữ liệu\. Google nêu rõ protected sheets/ranges không nên được sử dụng như một biện pháp security vì người dùng vẫn có thể sao chép, xuất hoặc tạo bản sao tùy quyền được cấp\.

Do đó, nên dùng thuật ngữ:

**“Bảo vệ tính toàn vẹn của công thức và dữ liệu khỏi chỉnh sửa ngoài ý muốn”**

thay vì:

**“bảo mật dữ liệu”\.**

Phần Filter Views là phù hợp về mặt ứng dụng\. Google xác nhận filter thông thường có thể ảnh hưởng đến cách bảng được hiển thị đối với người cùng truy cập, trong khi Filter Views cho phép nhiều người sử dụng các chế độ lọc khác nhau\. Tuy nhiên, nội dung nên giải thích dưới góc độ **cộng tác dữ liệu**, không cần sử dụng các mô tả như “không làm phiền người khác” hoặc “tha hồ lọc”\.

Phần Show Edit History nên được trình bày như một công cụ hỗ trợ truy vết thay đổi ở mức ô, không nên diễn đạt như một hệ thống kiểm toán đầy đủ\. Version History ở cấp file vẫn là công cụ chính để xem và khôi phục phiên bản tổng thể\.

Các khuyến nghị dạng “luôn dùng Protected Ranges cho toàn bộ cột công thức” hoặc “luôn sử dụng Filter View” nên chuyển thành các nguyên tắc có điều kiện\. Mức độ bảo vệ và loại filter cần phụ thuộc vào mô hình cộng tác, quyền người dùng và mục tiêu sử dụng\.

# SESSION 05 – THỰC HÀNH LÀM VIỆC VỚI TRANG TÍNH

### Bối cảnh nghiệp vụ cần được điều chỉnh theo hướng rõ ràng và thực tế hơn

Bối cảnh hiện sử dụng các cụm như **“quyết toán thù lao và khen thưởng định kỳ”, “tính chuẩn xác tuyệt đối”, “phân quyền bảo mật chặt chẽ”**\. Cách diễn đạt này tương đối nặng so với quy mô một bài thực hành gồm 10 nhân sự và bốn phòng ban\.

Nên đơn giản hóa bối cảnh thành một bài toán quản lý nhân sự cụ thể, chẳng hạn:

> Bộ phận Nhân sự cần lập bảng tính tổng hợp tiền thưởng cuối năm cho nhân viên dựa trên mức lương cơ bản và hệ số thưởng của từng phòng ban\.
> 
> 

Cách tiếp cận này vừa đủ bối cảnh nghiệp vụ, đồng thời giúp sinh viên tập trung vào các năng lực chính: **tổ chức dữ liệu – tra cứu – tính toán – định dạng – chia sẻ**\.

---

### Dữ liệu đầu vào nên được chuẩn hóa thay vì để sinh viên tự tạo hoàn toàn

Nhiệm vụ 1 yêu cầu sinh viên **tự khởi tạo dữ liệu giả lập cho 10 nhân sự**\. Điều này dẫn đến mỗi sinh viên sử dụng một bộ dữ liệu khác nhau, gây khó khăn khi kiểm tra tính đúng của công thức và so sánh kết quả giữa các bài\.

Nếu mục tiêu chính của Session 05 là kiểm tra năng lực sử dụng bảng tính, nên cung cấp một **bộ dữ liệu nguồn thống nhất** gồm Mã NV, Họ tên, Mã phòng ban và Lương cơ bản\. Sinh viên thực hiện các bước chuẩn hóa và tính toán trên cùng một dữ liệu\.

Nếu vẫn muốn đánh giá khả năng tự thiết kế bảng, có thể cung cấp dữ liệu thô và yêu cầu sinh viên tự xây dựng cấu trúc bảng từ dữ liệu đó\.

---

### Data Validation đang được đánh giá nhưng chưa được chuẩn bị trong Session 04

Nhiệm vụ 1 yêu cầu sử dụng **Data Validation/Dropdown** cho cột Mã phòng ban\. Tuy nhiên, nội dung này chưa được triển khai trong phần lý thuyết Session 04\.

Đây là điểm cần đồng bộ lại theo nguyên tắc:

**Kiến thức lý thuyết → Minh họa → Thực hành → Đánh giá\.**

Nên bổ sung Data Validation vào Lesson 2 Session 04 trước khi đưa thành yêu cầu bắt buộc của Session 05\.

Ngoài ra, bài thực hành nên quy định rõ dropdown được tạo **từ vùng dữ liệu của bảng ****`BangHeSo`**, thay vì chỉ nhập thủ công bốn giá trị `MKT`, `SALE`, `IT`, `HR`\. Như vậy bài tập mới thể hiện đúng tư duy **quản lý dữ liệu tham chiếu tập trung**\.

---

### Conditional Formatting cũng chưa được chuẩn bị trong phần lý thuyết

Nhiệm vụ 3 yêu cầu sinh viên thiết lập **Conditional Formatting** cho các khoản thưởng trên 30 triệu đồng\. Đây là một kỹ năng phù hợp với bài thực hành nhưng chưa được trình bày trong Session 04\.

Nên bổ sung nội dung này vào phần lý thuyết trước đó, đồng thời giải thích mục đích của định dạng có điều kiện là **hỗ trợ nhận diện các giá trị đáp ứng tiêu chí**, thay vì chỉ xem đây là thao tác đổi màu ô\.

---

### Yêu cầu VLOOKUP hoặc XLOOKUP chưa thống nhất với nội dung đã học

Session 04 hướng dẫn VLOOKUP, trong khi Session 05 cho phép sinh viên lựa chọn **VLOOKUP hoặc XLOOKUP**\. Nếu XLOOKUP chưa được giới thiệu trong phần lý thuyết thì không nên đưa vào yêu cầu đánh giá như một lựa chọn tương đương\.

Có thể lựa chọn một trong hai hướng:

- Chỉ yêu cầu VLOOKUP để bám sát kiến thức đã học\.

- Hoặc bổ sung XLOOKUP vào Session 04 dưới dạng kiến thức mở rộng rồi cho phép sinh viên lựa chọn\.

Điều này giúp đảm bảo tính công bằng trong đánh giá\.

---

### Yêu cầu “bắt buộc sử dụng F4” cần chuyển sang đánh giá đúng bản chất kỹ năng

Bài hiện yêu cầu sinh viên **“bắt buộc phải áp dụng ký hiệu địa chỉ tuyệt đối ****`$`**** bằng phím F4”**\.

Phím F4 chỉ là một phương thức hỗ trợ nhập tham chiếu tuyệt đối\. Người dùng hoàn toàn có thể nhập dấu `$` trực tiếp hoặc sử dụng phương pháp khác\. Trên một số laptop, F4 còn cần kết hợp với phím `Fn`\.

Do đó, tiêu chí nên tập trung vào kết quả:

> **Sử dụng tham chiếu tuyệt đối phù hợp để vùng dữ liệu tham chiếu không thay đổi khi sao chép công thức\.**
> 
> 

Không nên đánh giá dựa trên việc sinh viên sử dụng một phím cụ thể\.

---

### Công thức tính tiền thưởng đang được trình bày theo dạng khái niệm, chưa phải cú pháp có thể thực hiện trực tiếp

Bài yêu cầu thiết lập:

`=Lương_Cơ_Bản * Hệ_Số_Thưởng`

Nếu `Lương_Cơ_Bản` và `Hệ_Số_Thưởng` chưa được thiết lập dưới dạng Named Range thì đây không phải cú pháp mà sinh viên có thể nhập trực tiếp vào Google Sheets\.

Nên sử dụng địa chỉ ô cụ thể, chẳng hạn:

`=D2*E2`

hoặc ghi rõ đây chỉ là **logic tính toán**, sau đó yêu cầu sinh viên tự xác định địa chỉ ô phù hợp\.

Điều này giúp phân biệt rõ giữa **mô hình nghiệp vụ** và **công thức bảng tính**\.

---

### Cần xem xét tính hợp lý của “hệ số thưởng”

Bảng `BangHeSo` sử dụng các hệ số `2.0`, `2.5`, `1.8`, `1.5`, sau đó tính:

**Tiền thưởng = Lương cơ bản × Hệ số thưởng\.**

Về mặt tính toán, công thức không có vấn đề\. Tuy nhiên, về nghiệp vụ, nên giải thích rõ hệ số này đại diện cho **số tháng lương thưởng**, **hệ số khen thưởng** hay một chỉ số quy đổi khác\. Nếu không, sinh viên chỉ thực hiện phép nhân mà chưa hiểu ý nghĩa của dữ liệu\.

Có thể ghi:

> Hệ số thưởng thể hiện số tháng lương cơ bản được sử dụng để xác định mức thưởng cuối năm\.
> 
> 

Như vậy bối cảnh nghiệp vụ sẽ rõ ràng hơn\.

---

### Tên Nhiệm vụ 3 chưa phản ánh đúng nội dung “trực quan hóa dữ liệu”

Nhiệm vụ 3 được đặt tên **“Chuẩn hóa Định dạng \& Trực quan hóa Dữ liệu”**, nhưng nội dung chỉ gồm định dạng tiền tệ, Freeze Row và Conditional Formatting\.

Các nội dung này chủ yếu thuộc nhóm **định dạng và hỗ trợ đọc dữ liệu**, chưa phải trực quan hóa dữ liệu theo nghĩa biểu đồ hoặc dashboard\.

Có thể đổi tên thành:

> **Chuẩn hóa định dạng và hỗ trợ nhận diện dữ liệu**
> 
> 

Hoặc nếu muốn giữ “trực quan hóa dữ liệu”, cần bổ sung một biểu đồ đơn giản, chẳng hạn:

- Tổng tiền thưởng theo phòng ban\.

- Tiền thưởng trung bình theo phòng ban\.

- So sánh tổng quỹ thưởng giữa các đơn vị\.

Việc bổ sung biểu đồ cũng giúp khớp với mô tả Session 04 trên website, trong đó biểu đồ được xác định là một nội dung của phần bảng tính\.

---

### Định dạng tiền tệ cần thống nhất với Locale

Ví dụ hiện sử dụng `25,000,000 VNĐ`\. Nếu bảng tính được thiết lập Locale Việt Nam, cách hiển thị dấu phân cách có thể khác và đơn vị tiền tệ phù hợp hơn là `₫` hoặc định dạng VND theo thiết lập của Sheets\.

Nên yêu cầu:

> **Định dạng các cột tài chính theo kiểu tiền tệ Việt Nam phù hợp với Locale của trang tính\.**
> 
> 

Cách này đánh giá năng lực định dạng dữ liệu thay vì yêu cầu sinh viên tái tạo chính xác một chuỗi hiển thị\.

---

### Nhiệm vụ phân quyền chưa phù hợp với phương thức nộp `.xlsx`

Bài cho phép sinh viên nộp **đường dẫn Google Sheets hoặc file ****`.xlsx`**, đồng thời dành 20% điểm cho việc thiết lập quyền Viewer/Commenter\.

Nếu sinh viên nộp `.xlsx`, giảng viên không thể đánh giá trực tiếp cấu hình chia sẻ của file Google Sheets\. Hai phương thức nộp vì vậy chưa đo được cùng một tập năng lực\.

Nên lựa chọn:

**Phương án phù hợp hơn:** yêu cầu bắt buộc nộp link Google Sheets để đánh giá cả công thức và permission\.

Nếu cần lưu trữ bản sao, có thể yêu cầu nộp thêm `.xlsx`, nhưng không nên sử dụng `.xlsx` thay thế cho link khi phân quyền là một tiêu chí đánh giá\.

---

### Quyền Viewer hoặc Commenter cần được thống nhất

Bài cho phép giảng viên nhận **Commenter hoặc Viewer**\. Hai quyền này có chức năng khác nhau\.

Nếu giảng viên cần ghi nhận xét trực tiếp trên bảng tính thì nên quy định **Commenter**\.

Nếu chỉ kiểm tra sản phẩm thì Viewer có thể đủ\.

Nên lựa chọn một quyền thống nhất để đảm bảo tất cả bài được nộp trong cùng điều kiện\.

Cụm **“nghiêm cấm cấp quyền Editor để bảo đảm tính khách quan”** cũng nên chuyển sang cách diễn đạt học thuật hơn:

> “Không cấp quyền Editor nhằm bảo toàn trạng thái bài nộp sau thời điểm kết thúc\.”
> 
> 

Lý do này phù hợp hơn về mặt quản lý đánh giá\.

---

### Tỷ trọng 20% cho phân quyền cần được cân nhắc lại

Trong một bài thực hành trọng tâm là **làm việc với trang tính**, Nhiệm vụ 4 về chia sẻ và phân quyền đang chiếm 20% tổng điểm, ngang với toàn bộ phần định dạng và trực quan hóa\.

Trong khi đó, việc chia sẻ tài liệu chỉ gồm một số thao tác tương đối ngắn và còn được tiếp tục phát triển ở Session 08 về cộng tác trực tuyến\.

Có thể cân nhắc phân bổ lại:

- Cấu trúc dữ liệu: 20%

- Công thức và hàm: 40%

- Định dạng, kiểm soát dữ liệu và trực quan hóa: 30%

- Chia sẻ/nộp bài: 10%

Cách phân bổ này phản ánh tốt hơn trọng tâm năng lực của Session 05\.

---

### Quy mô 10 nhân sự hơi nhỏ đối với một số tính năng được đánh giá

Bộ dữ liệu chỉ gồm 10 nhân sự, trong khi bài yêu cầu Freeze Row, Data Validation, tra cứu tự động và Conditional Formatting\.

Với 10 dòng dữ liệu, Freeze Row gần như chưa thể hiện được giá trị thực tế vì người dùng không cần cuộn nhiều\.

Có thể tăng bộ dữ liệu lên khoảng **20–30 bản ghi**\. Quy mô này vẫn phù hợp với sinh viên mới nhưng đủ để các chức năng lọc, freeze, validation và conditional formatting có ý nghĩa hơn\.

---

### Nên bổ sung yêu cầu kiểm tra tính đúng của dữ liệu và công thức

Bài hiện tập trung vào việc tạo công thức nhưng chưa yêu cầu sinh viên **kiểm tra hoặc xác thực kết quả**\. Đây là một kỹ năng quan trọng khi làm việc với spreadsheet\.

Có thể bổ sung một yêu cầu ngắn:

> Kiểm tra tối thiểu 2–3 bản ghi bằng phép tính thủ công để xác nhận kết quả của hàm tra cứu và công thức tiền thưởng\.
> 
> 

Hoặc cung cấp một số kết quả chuẩn để sinh viên tự đối chiếu\.

Điều này hình thành tư duy rằng **công thức chạy được chưa đồng nghĩa với mô hình đã chính xác**\.

---

### Bài thực hành chưa khai thác rõ kỹ năng tổ chức dữ liệu đã đề xuất ở Session 04

Session 05 có hai sheet `Data` và `BangHeSo`, đây là cơ hội tốt để kiểm tra tư duy **tách dữ liệu giao dịch và dữ liệu danh mục**\. Tuy nhiên, bài hiện mới yêu cầu thực hiện thao tác mà chưa giải thích lý do của cấu trúc này\.

Nên bổ sung ngắn:

> `BangHeSo` đóng vai trò bảng danh mục tham chiếu, giúp quản lý hệ số tại một nguồn duy nhất; sheet `Data` chỉ lưu mã phòng ban và tra cứu hệ số khi cần\.
> 
> 

Điều này giúp sinh viên hiểu tại sao không nên nhập thủ công hệ số thưởng cho từng nhân viên\.

---

### Cần bổ sung rubric cụ thể hơn cho từng nhiệm vụ

Bài hiện có tỷ trọng 20% – 40% – 20% – 20%, nhưng chưa xác định rõ mức độ hoàn thành tương ứng với từng mức điểm\.

Ví dụ, Nhiệm vụ 2 có thể chia:

- Hàm tra cứu đúng: 15%\.

- Tham chiếu vùng chính xác: 10%\.

- Công thức tiền thưởng đúng: 5%\.

- SUM và AVERAGE đúng: 10%\.

Hoặc xây rubric theo các mức **đạt đầy đủ – đạt phần lớn – đạt một phần – chưa đạt**\.

Điều này giúp việc chấm bài minh bạch và nhất quán hơn\.

# SESSION 06 – THIẾT KẾ BÀI THUYẾT TRÌNH

## Lesson 1 – Thiết kế bài thuyết trình với Google Slides

Phần mở đầu đang gắn **Presentation Zen** khá trực tiếp với các nghiên cứu về tâm lý học nhận thức và Cognitive Overload\. Presentation Zen phù hợp để sử dụng như một **khung thực hành về thiết kế và trình bày**, nhưng không nên được trình bày như một lý thuyết tâm lý học nhận thức đã được chuẩn hóa\. Nếu muốn giải thích cơ sở khoa học của việc giảm mật độ thông tin trên slide, nên tham chiếu thêm các nghiên cứu về Cognitive Load hoặc Multimedia Learning; còn Presentation Zen nên được giới thiệu là phương pháp/triết lý thiết kế của Garr Reynolds\.

Nguyên tắc **“One Idea per Slide”** nên được trình bày như một định hướng thiết kế thay vì quy tắc bắt buộc\. Trong nhiều báo cáo quản trị, một slide có thể cần trình bày đồng thời một kết luận, biểu đồ và một số bằng chứng hỗ trợ\. Trọng tâm nên là **mỗi slide cần có một thông điệp chính rõ ràng**, thay vì giới hạn cứng một nội dung trên mỗi slide\.

Tương tự, **quy tắc 6x6** hiện được trình bày như một phương pháp tối ưu cho báo cáo định kỳ\. Đây chủ yếu là một heuristic phổ biến trong thực hành trình chiếu, không phải chuẩn học thuật áp dụng cho mọi loại slide\. Nên chuyển thành ví dụ về cách kiểm soát mật độ văn bản và nhấn mạnh nguyên tắc: **giảm nội dung không cần thiết, ưu tiên thông điệp cốt lõi và khả năng đọc**\.

Phần 16:9 đang mô tả đây là “tiêu chuẩn hiện đại” và có khả năng loại bỏ viền đen so với 4:3\. Cần điều chỉnh theo hướng: **16:9 là tỷ lệ phổ biến trên phần lớn màn hình và thiết bị trình chiếu hiện nay**, nhưng khả năng xuất hiện viền đen vẫn phụ thuộc vào tỷ lệ của thiết bị hiển thị và cấu hình trình chiếu\. Không nên xem 4:3 là định dạng không còn phù hợp trong mọi tình huống\.

Case Airbnb có giá trị tốt về mặt phân tích cấu trúc pitch deck, nhưng phần kết luận rằng chính cấu trúc deck này **“đã giúp Airbnb thuyết phục thành công 600\.000 USD vốn hạt giống”** đang thể hiện quan hệ nhân quả chưa có đủ cơ sở từ nguồn dẫn\. Nên sử dụng deck như **case phân tích cách tổ chức Problem – Solution – Market – Business Model**, tránh khẳng định rằng thiết kế slide trực tiếp tạo ra kết quả gọi vốn\.

Nguồn tham khảo về Airbnb cũng cần rà soát lại khả năng truy xuất của cụm **“Y Combinator Archives”**\. Nếu không có tài liệu gốc xác nhận cụ thể, nên thay bằng nguồn có thể truy cập và kiểm chứng rõ ràng\.

Phần tài liệu tham khảo ghi **“Harvard Business School Publishing\. \(2020\)\. HBR Guide to Persuasive Presentations”**cần kiểm tra lại thông tin thư mục\. Tác phẩm *HBR Guide to Persuasive Presentations* gắn với Nancy Duarte và nên được trích dẫn đúng tác giả, năm xuất bản và nhà xuất bản thay vì chỉ ghi tên tổ chức\.

Phần Speaker Notes hiện khuyến nghị đưa “toàn bộ dẫn chứng định lượng chi tiết” vào ghi chú\. Nên diễn đạt linh hoạt hơn: Speaker Notes phù hợp để lưu **kịch bản, số liệu bổ sung, nguồn tham khảo và lời nhắc**, nhưng những số liệu cần người nghe nhìn thấy để hiểu luận điểm vẫn nên xuất hiện trực tiếp trên slide\.

Bảng phím tắt cần được rà soát lại theo tài liệu hiện hành của Google Slides\. Các phím `Ctrl + F5`, `B`, `W`, `S` và `[số] + Enter` hiện được Google hỗ trợ khi trình chiếu, nhưng nên ghi rõ các phím như `B/W/S` được sử dụng **trong chế độ trình chiếu**, tránh để người học áp dụng ở chế độ chỉnh sửa\.

---

## Lesson 2 – Các tính năng cơ bản trong Google Slides

Tên Lesson là **“Các tính năng cơ bản”**, nhưng nội dung hiện tập trung khá nhiều vào các chức năng có mức độ cao hơn như Edit Theme, Linked Charts và Animation by Paragraph\. Vì vậy, phạm vi bài chưa thực sự thống nhất với tên gọi\.

Nếu đây là Lesson về tính năng cơ bản, nên bổ sung hoặc làm rõ trước các nội dung như:

**Theme – Layout – Template – Text Box – Image – Shape – Table – Chart – Speaker Notes – Transition – Animation\.**

Sau đó mới phát triển sang Edit Theme và Linked Charts\.

Ngược lại, nếu những kiến thức cơ bản đã được thực hành trong Lesson 1, có thể đổi tên Lesson 2 thành:

**“Thiết kế và quản lý bài trình bày nâng cao trong Google Slides”\.**

Thuật ngữ **Slide Master / Theme Master** cần được chuẩn hóa theo giao diện Google Slides hiện hành\. Google hiện sử dụng các khái niệm **Theme, Layout, Template và Edit theme** trong tài liệu hỗ trợ chính thức\. Nên tránh sử dụng hệ thuật ngữ của PowerPoint như thể đây là tên gọi chính thức trong Google Slides\.

Phần Edit Theme nên giải thích rõ mối quan hệ:

**Theme → Layout → Placeholder → Slide**

thay vì chủ yếu mô tả “tầng Master”\. Cách này giúp sinh viên hiểu cấu trúc thiết kế của Google Slides và cũng dễ chuyển đổi kiến thức sang PowerPoint hoặc Canva\.

Case **Apple Keynote** cần điều chỉnh đáng kể\. Việc quan sát rằng các bài trình chiếu của Apple có tính nhất quán về kiểu chữ, bố cục và nhận diện là hợp lý; tuy nhiên, nội dung hiện khẳng định rằng sự đồng bộ này **“bắt nguồn từ việc quản trị tập trung thông qua hệ thống Slide Master”** của đội ngũ Apple\. Đây là thông tin về quy trình nội bộ của Apple và cần có nguồn xác nhận trực tiếp nếu muốn trình bày như một sự kiện thực tế\.

Nên chuyển case Apple thành:

> “Có thể quan sát tính nhất quán cao về kiểu chữ, màu sắc và bố cục trong các sự kiện Apple Keynote\. Đây là ví dụ phù hợp để phân tích vai trò của hệ thống nhận diện và template trong thiết kế bài trình bày\.”
> 
> 

Sau đó liên hệ rằng **Google Slides có thể sử dụng Edit theme để tạo tính nhất quán tương tự**, thay vì khẳng định Apple sử dụng chính kỹ thuật đó\.

Nguồn **“Apple Human Interface Guidelines: Layout, Typography and Presentation Standards”** cũng cần kiểm tra lại\. Apple Human Interface Guidelines có các nội dung về layout và typography cho sản phẩm/giao diện, nhưng không nên mô tả đây là bộ tiêu chuẩn chính thức cho thiết kế presentation nếu không có tài liệu tương ứng\.

Phần Linked Charts là phù hợp nhưng nên làm rõ biểu đồ **không tự động thay đổi ngay lập tức** khi dữ liệu Google Sheets thay đổi; người dùng có thể nhận tùy chọn **Update** để cập nhật dữ liệu trong Slides\. Cách mô tả hiện tại về cơ bản đã nhắc đến Update, nên duy trì cách diễn đạt này và tránh sử dụng các cụm như “tự động làm mới hoàn toàn”\.

Nội dung Animation by Paragraph nên được trình bày là một **phương án kiểm soát trình tự xuất hiện của thông tin**, không nên khẳng định rằng đây luôn là cách tốt hơn so với hiển thị đồng thời\. Trong một số slide tổng hợp, người nghe cần nhìn thấy toàn bộ cấu trúc để so sánh các thành phần\.

Các câu như **“luôn khởi đầu dự án bằng Edit theme”**, **“chỉ sử dụng Fade in”** cũng nên chuyển từ quy định cố định thành khuyến nghị\. Với một bài trình bày ngắn 3–5 slide, việc thiết lập theme riêng có thể không cần thiết; loại hiệu ứng sử dụng cũng nên phụ thuộc vào mục đích truyền tải\.

---

## Lesson 3 – Thiết kế bài thuyết trình trực tuyến \(Lark Slides, Canva\)

Đây là nội dung cần ưu tiên điều chỉnh nhất của Session 06\.

Tên Lesson xác định **“Lark Slides, Canva”**, nhưng toàn bộ nội dung thực tế đang tập trung vào Canva và chưa có phần nội dung tương ứng về Lark Slides\.

Cần lựa chọn một trong hai hướng:

**Hướng 1:** giữ tên lesson và bổ sung Lark Slides\.

Nội dung có thể gồm:

**Lark Slides → tạo bài trình bày → template/layout → cộng tác thời gian thực → comment/@mention → phân quyền → chia sẻ và sử dụng trong hệ sinh thái Lark\.**

Sau đó mới chuyển sang Canva để phân tích cách tiếp cận thiên về visual design\.

**Hướng 2:** nếu không triển khai Lark Slides, đổi tên lesson thành:

**“Thiết kế và cộng tác bài thuyết trình trực tuyến với Canva”\.**

Phần mở đầu đang tạo đối lập giữa Canva và “các công cụ truyền thống”, cho rằng công cụ truyền thống mất nhiều thời gian ghép file và khó duy trì tính nhất quán giữa các thành viên\. Trong khi Google Slides ở hai lesson trước cũng đã là công cụ cloud hỗ trợ cộng tác thời gian thực\. Nên điều chỉnh mạch so sánh thành:

> Google Slides tập trung vào xây dựng và cộng tác trên presentation thông dụng, trong khi Canva cung cấp hệ sinh thái visual và template phong phú hơn cho các nhu cầu thiết kế truyền thông\.
> 
> 

Cách này phản ánh đúng sự khác biệt về **định hướng sử dụng**, thay vì tạo cảm giác Canva giải quyết vấn đề mà Google Slides không có\.

Câu **“tạo bài thuyết trình chuyên nghiệp với tốc độ nhanh gấp nhiều lần”** chưa có cơ sở định lượng và nên bỏ hoặc chuyển thành:

> “có thể rút ngắn thời gian thiết kế trong những tình huống phù hợp nhờ hệ thống template và thư viện tài nguyên trực quan\.”
> 
> 

Một số tính năng Canva được trình bày như khả dụng chung cho tất cả người dùng nhưng thực tế phụ thuộc vào gói sử dụng\. Đặc biệt, **Brand Kit là tính năng thuộc Canva Pro/Business** theo tài liệu chính thức hiện tại\.

Do đó, khi đưa Brand Kit vào bài học cần ghi rõ:

> “Khả năng sử dụng Brand Kit phụ thuộc vào gói Canva của người dùng\.”
> 
> 

Nếu sinh viên sử dụng tài khoản miễn phí, không nên biến Brand Kit thành yêu cầu bắt buộc\.

Phần Template Link cũng cần được kiểm tra lại theo giao diện và gói Canva đang sử dụng\. Các tính năng liên quan tới Brand Templates hoặc quản trị thương hiệu có thể phụ thuộc gói tài khoản\. Không nên xây dựng learning outcome dựa trên một tính năng mà không đảm bảo toàn bộ sinh viên có quyền truy cập\.

Câu **“bản gốc được bảo toàn nguyên vẹn 100%”** nên chuyển thành:

> “người nhận làm việc trên bản sao riêng, qua đó giảm nguy cơ chỉnh sửa trực tiếp bản gốc\.”
> 
> 

Phần Canva Live là phù hợp và hiện Canva vẫn hỗ trợ người xem tham gia qua mã truy cập để gửi câu hỏi/phản hồi\. Tuy nhiên, đây nên được xem là **tính năng mở rộng cho tương tác khi trình bày**, không phải nội dung trọng tâm của thiết kế slide\.

Phần xuất `.pptx` để dự phòng cần bổ sung một lưu ý quan trọng: khi chuyển từ Canva sang PowerPoint, một số font, animation, video, hiệu ứng hoặc bố cục có thể không được giữ hoàn toàn giống bản gốc\. Do đó, nếu yêu cầu sinh viên tải `.pptx` dự phòng thì cần hướng dẫn **mở và kiểm tra lại file sau khi xuất**\.

Quy trình phân chia nhóm theo kiểu:

A làm slide 1–4, B làm slide 5–8\.\.\.

giúp phân công rõ ràng nhưng có thể dẫn tới tình trạng mỗi thành viên phát triển nội dung tương đối độc lập\. Nên bổ sung một bước **thống nhất storyline, key message và nguyên tắc thiết kế trước khi chia slide**, sau đó có bước review chéo để đảm bảo tính liền mạch của toàn bộ deck\.

Các quy tắc **“tối đa 2 font”, “3 màu chủ đạo”** phù hợp như hướng dẫn thực hành cho người mới, nhưng không nên được mô tả như chuẩn thiết kế chuyên nghiệp áp dụng cho mọi bài trình bày\. Nên ghi rõ đây là **nguyên tắc khuyến nghị nhằm giúp người học duy trì tính nhất quán trong bài thực hành**\.

Phần “slide so sánh hai phương án” sử dụng màu xanh cho ưu điểm và đỏ cho nhược điểm cần lưu ý thêm về khả năng tiếp cận\. Không nên truyền đạt ý nghĩa chỉ bằng màu sắc; nên duy trì thêm ký hiệu, nhãn hoặc văn bản như “Ưu điểm” và “Hạn chế”\.

---

## Vấn đề về cấu trúc chung của Session 06

Hiện Lesson 1 đã dạy khá nhiều **nguyên tắc thiết kế**, Lesson 2 tập trung vào tính năng nâng cao và Lesson 3 lại tập trung mạnh vào cộng tác Canva\. Tuy nhiên, một số kiến thức cơ bản về thao tác Google Slides chưa được triển khai thành hệ thống rõ ràng\.

Có thể tái cấu trúc mạch ba lesson như sau:

**Lesson 1 – Tư duy và nguyên tắc thiết kế bài thuyết trình**
Mục tiêu – người nghe – thông điệp – storyline – hierarchy – typography – màu sắc – hình ảnh – dữ liệu\.

**Lesson 2 – Thiết kế và trình chiếu bằng Google Slides**
Theme – Layout – Text – Image – Shape – Chart – Edit Theme – Animation – Notes – Presenter View – collaboration\.

**Lesson 3 – Thiết kế và cộng tác trên các nền tảng trực tuyến**
Lark Slides \+ Canva, tập trung vào điểm tương đồng, khác biệt và cách lựa chọn công cụ\.

Mạch này sẽ rõ hơn so với hiện tại, trong đó Lesson 1 vừa dạy nguyên lý vừa đi sâu Presenter View và phím tắt, còn Lesson 2 được gọi là “cơ bản” nhưng lại chứa nhiều chức năng nâng cao\.

# SESSION 07 – THỰC HÀNH THIẾT KẾ BÀI THUYẾT TRÌNH

### Cần thống nhất nền tảng thực hành với Session 06

Session 06 tập trung vào **Google Slides và Canva**, trong khi Session 07 lại yêu cầu nộp duy nhất tệp `.pptx`, đồng thời sử dụng các thuật ngữ và tính năng đặc trưng của PowerPoint như **SmartArt và Slide Master**\.

Điều này tạo ra sự chưa thống nhất giữa phần lý thuyết và phần thực hành\. Nếu mục tiêu của học phần là Google Slides/Canva, bài thực hành nên được thiết kế chủ yếu trên các nền tảng này\. Nếu muốn đánh giá năng lực PowerPoint thì cần bổ sung PowerPoint vào Session 06 trước khi đưa thành yêu cầu bắt buộc ở Session 07\.

---

### SmartArt chưa phù hợp với nền tảng đã được giảng dạy

Trang chiếu 3 yêu cầu sinh viên sử dụng **SmartArt để trực quan hóa quy trình ba bước**\. SmartArt là chức năng của Microsoft PowerPoint, trong khi Google Slides sử dụng các công cụ như Shapes, Lines hoặc các dạng Diagram thay vì SmartArt theo cách của PowerPoint\.

Nên chuyển yêu cầu từ tên chức năng cụ thể sang **năng lực trực quan hóa quy trình**, ví dụ:

> Thiết kế sơ đồ trực quan thể hiện quy trình ba bước bằng shape, diagram hoặc công cụ tương đương\.
> 
> 

Cách này giúp sinh viên có thể thực hiện trên Google Slides, PowerPoint hoặc Canva mà vẫn đáp ứng cùng một learning outcome\.

---

### Thuật ngữ Master Slide cần được chuẩn hóa

Bài thực hành yêu cầu logo được cấu hình thông qua **Slide Master**, trong khi Session 06 sử dụng song song các thuật ngữ “Slide Master”, “Theme Master” và “Edit theme”\.

Google Slides hiện sử dụng **Theme, Layout và Edit theme** trong tài liệu chính thức\.

Nếu tiếp tục cho phép nhiều nền tảng, nên viết theo kết quả:

> Thiết lập logo và các yếu tố nhận diện ở cấp theme/master để được áp dụng nhất quán trên các trang chiếu\.
> 
> 

Sau đó có thể hướng dẫn riêng:

- Google Slides: Edit theme\.

- PowerPoint: Slide Master\.

---

### Yêu cầu nộp `.pptx` có thể làm thay đổi sản phẩm nếu sinh viên thiết kế trên Google Slides hoặc Canva

Nếu sinh viên xây dựng bài bằng Google Slides hoặc Canva rồi xuất sang PowerPoint, một số hiệu ứng, font chữ, bố cục hoặc đối tượng có thể thay đổi khi chuyển đổi định dạng\.

Trong khi đó, giảng viên lại đánh giá trực tiếp **animation và hệ thống master/theme** trên file `.pptx`\.

Do đó, nên quy định rõ một trong hai hướng:

**Nếu đánh giá trên PowerPoint:** yêu cầu sinh viên thực hiện trực tiếp trên PowerPoint\.

**Nếu cho phép Google Slides/Canva:** nộp thêm link file gốc cùng với bản `.pptx` hoặc PDF để đối chiếu\.

Điều này giúp tránh việc đánh giá sai lệch do quá trình chuyển đổi định dạng\.

---

### Bối cảnh “Pitch Deck gọi vốn” chưa hoàn toàn phù hợp với dữ liệu được yêu cầu

Trang Problem yêu cầu sinh viên **lượng hóa vấn đề bằng một chỉ số định lượng**, trong khi trang Traction yêu cầu tạo biểu đồ mô phỏng tốc độ tăng trưởng doanh thu\.

Tuy nhiên, bài thực hành không cung cấp bộ dữ liệu đầu vào hoặc nguồn thông tin để sinh viên sử dụng\. Điều này có thể khiến sinh viên phải tự tạo số liệu, từ đó bài tập chuyển một phần từ thiết kế trình bày sang xây dựng nội dung kinh doanh\.

Nên cung cấp một **bộ dữ liệu và nội dung nguồn thống nhất**, ví dụ:

- Mô tả dự án\.

- Số liệu về vấn đề thị trường\.

- Quy trình giải pháp\.

- Doanh thu hoặc số người dùng theo thời gian\.

- Số vốn cần huy động\.

Sau đó yêu cầu sinh viên **chuyển nội dung có sẵn thành slide trực quan**\.

Cách này phù hợp hơn với tên bài “thiết kế bài thuyết trình dựa theo nội dung có sẵn” và giúp đánh giá đúng năng lực thiết kế thay vì năng lực xây dựng mô hình startup\.

---

### Cụm “mô phỏng tốc độ tăng trưởng doanh thu” cần làm rõ

Nếu số liệu doanh thu là giả lập, cần ghi rõ đây là **dữ liệu thực hành giả định**\. Không nên để sinh viên tự tạo số liệu mà không có quy định, đặc biệt trong bối cảnh Pitch Deck, nơi Traction thường được hiểu là bằng chứng thực tế về mức độ phát triển của dự án\.

Có thể thay bằng:

> “Sử dụng bộ dữ liệu doanh thu giả định được cung cấp để xây dựng biểu đồ cột thể hiện xu hướng tăng trưởng\.”
> 
> 

Như vậy vừa đảm bảo tính học thuật vừa tránh tạo nhầm lẫn về ý nghĩa của Traction\.

---

### Cấu trúc 5 slide đang thiếu một số thành phần của Pitch Deck nhưng lại được gọi là cấu trúc chuẩn

Bài yêu cầu 5 slide gồm:

**Title → Problem → Solution → Traction → Ask\.**

Đây có thể là một cấu trúc rút gọn phù hợp với bài thực hành, nhưng không nên mô tả là **“Cấu trúc 5 trang chiếu chuẩn mực”** của một Pitch Deck, vì pitch deck thực tế thường còn có các nội dung như thị trường, mô hình kinh doanh, cạnh tranh, đội ngũ hoặc kế hoạch sử dụng vốn\.

Nên ghi:

> “Cấu trúc Pitch Deck rút gọn gồm 5 trang chiếu phục vụ bài thực hành\.”
> 
> 

Cách diễn đạt này chính xác hơn về phạm vi\.

---

### Yêu cầu Presentation Zen nên chuyển thành tiêu chí thiết kế cụ thể

Bối cảnh yêu cầu “vận dụng triệt để triết lý Presentation Zen”, nhưng đây là khái niệm tương đối rộng và khó đánh giá trực tiếp\.

Nên chuyển thành các tiêu chí quan sát được:

- Mỗi slide có thông điệp chính rõ ràng\.

- Mật độ văn bản hợp lý\.

- Có khoảng trắng\.

- Hình ảnh và biểu đồ hỗ trợ trực tiếp cho thông điệp\.

- Bố cục nhất quán\.

- Hạn chế yếu tố trang trí không phục vụ nội dung\.

Như vậy rubric sẽ có tính đo lường cao hơn\.

---

### Yêu cầu “nền đơn sắc hoặc tối giản” đang giới hạn không cần thiết phương án thiết kế

Bài yêu cầu nền đơn sắc hoặc tối giản và “loại bỏ hoàn toàn hình ảnh nền gây nhiễu thị giác”\.

Phần “gây nhiễu thị giác” là hợp lý, nhưng không nhất thiết phải mặc định nền đơn sắc\. Hình ảnh nền vẫn có thể được sử dụng hiệu quả nếu đảm bảo độ tương phản và phục vụ thông điệp\.

Nên chuyển tiêu chí thành:

> “Nền và các yếu tố hình ảnh phải đảm bảo khả năng đọc, độ tương phản và không cạnh tranh với nội dung chính\.”
> 
> 

---

### Phần Animation đang kết hợp logic của Google Slides và PowerPoint

Bài yêu cầu `Fade/Appear`, xuất hiện tuần tự và **By paragraph**\. Google Slides có hỗ trợ animate lists “By paragraph”, trong khi PowerPoint cũng có cơ chế tương tự nhưng cách thiết lập khác\.

Nếu bài cho phép nhiều nền tảng, nên chuyển từ thao tác sang kết quả:

> “Thiết lập để ba bước của quy trình xuất hiện tuần tự theo tiến trình thuyết trình\.”
> 
> 

Không cần bắt buộc cùng một tên tùy chọn trên mọi nền tảng\.

---

### Quy định Transition nên mang tính định hướng thay vì giới hạn vào hai hiệu ứng

Bài hiện chỉ cho phép **Fade hoặc Push** và không sử dụng các hiệu ứng khác\.

Nên đánh giá theo nguyên tắc:

> “Hiệu ứng chuyển trang cần nhất quán, tiết chế và hỗ trợ mạch trình bày\.”
> 
> 

Fade có thể được đưa ra như lựa chọn khuyến nghị, nhưng không cần coi là một trong hai hiệu ứng duy nhất đáp ứng tính chuyên nghiệp\.

---

### Tỷ trọng 20% cho Animation cần cân nhắc lại

Animation và Transition hiện chiếm **20% tổng điểm**, trong khi đây chỉ là một phần nhỏ của năng lực thiết kế bài trình bày\.

Có thể cân nhắc giảm tỷ trọng animation và tăng điểm cho:

- Cấu trúc thông tin\.

- Visual hierarchy\.

- Biểu đồ và trực quan hóa\.

- Tính nhất quán của theme/layout\.

- Khả năng truyền tải thông điệp\.

Ví dụ:

**Nội dung và cấu trúc: 35%**
**Thiết kế trực quan và theme: 45%**
**Animation/Transition: 10%**
**Hoàn thiện và bàn giao: 10%**

Cách phân bổ này phản ánh tốt hơn mục tiêu của Session 07\.

---

### Chưa có tiêu chí đánh giá chất lượng biểu đồ

Trang Traction bắt buộc sử dụng biểu đồ cột nhưng rubric chưa đề cập tới cách đánh giá biểu đồ\.

Nên bổ sung các tiêu chí:

- Dữ liệu chính xác\.

- Chọn loại biểu đồ phù hợp\.

- Tiêu đề biểu đồ phản ánh thông điệp\.

- Trục và đơn vị rõ ràng\.

- Hạn chế thành phần trang trí không cần thiết\.

- Không làm sai lệch tỷ lệ dữ liệu\.

Điều này giúp bài thực hành đánh giá cả năng lực trực quan hóa dữ liệu đã được giới thiệu ở phần bảng tính\.

---

### Chưa đánh giá khả năng sử dụng Speaker Notes và kỹ năng trình chiếu

Session 06 đã giới thiệu Speaker Notes, Presenter View và tư duy người thuyết trình là trung tâm, nhưng Session 07 chỉ chấm file thiết kế mà không kiểm tra các nội dung này\.

Nếu mục tiêu chỉ là **thiết kế slide**, có thể giữ như hiện tại nhưng nên bỏ các nội dung về Presenter View khỏi learning outcome thực hành\.

Nếu muốn đánh giá đầy đủ kỹ năng thuyết trình, có thể bổ sung một yêu cầu nhỏ:

> Mỗi slide có Speaker Notes ngắn mô tả thông điệp người trình bày cần truyền đạt\.
> 
> 

Hoặc thực hiện phần trình bày ngắn 3–5 phút\.

---

### Cần xây dựng rubric chi tiết hơn

Session 07 hiện mới chia tỷ trọng **40% – 40% – 20%**, nhưng chưa xác định rõ tiêu chí và mức độ hoàn thành\.

Nên tách thành các tiêu chí cụ thể như:

- Đúng cấu trúc 5 slide\.

- Nội dung cô đọng\.

- Thông điệp rõ ràng\.

- Chất lượng visual hierarchy\.

- Tính nhất quán của theme/layout\.

- Biểu đồ đúng và dễ đọc\.

- Quy trình được trực quan hóa rõ ràng\.

- Animation phù hợp\.

- File hoạt động ổn định khi trình chiếu\.

Việc này sẽ làm tăng tính minh bạch và nhất quán trong chấm điểm\.

# SESSION 08 – CHIA SẺ VÀ CỘNG TÁC TRỰC TUYẾN

## Lesson 1 – Lưu trữ và chia sẻ tài nguyên online

Phần mở đầu hiện đang đặt lưu trữ vật lý và lưu trữ đám mây trong quan hệ thay thế khá rõ rệt, trong khi trên thực tế hai hình thức này thường được sử dụng bổ sung cho nhau\. Nên điều chỉnh theo hướng làm rõ: lưu trữ đám mây hỗ trợ **truy cập từ nhiều thiết bị, cộng tác và chia sẻ thuận tiện**, còn lưu trữ cục bộ vẫn có vai trò trong sao lưu, làm việc ngoại tuyến hoặc quản lý dữ liệu có yêu cầu đặc thù\.

Mô hình **cây thư mục ba tầng** đang được gọi là “mô hình chuẩn mực”\. Đây nên được xác định là **một phương án tổ chức tài liệu được khuyến nghị trong học phần**, không phải cấu trúc chung áp dụng cho mọi dự án\. Với các dự án lớn, cấu trúc thư mục có thể được tổ chức theo phòng ban, quy trình, loại tài liệu, vòng đời tài liệu hoặc quyền truy cập\.

Tương tự, quy ước đặt tên tệp theo dạng `[Tên dự án]_[Nội dung]_[Ngày]_[Phiên bản]` có tính thực hành tốt nhưng nên được giới thiệu là một **mẫu quy ước**, không phải quy tắc bắt buộc\. Trong môi trường cộng tác trên Google Docs/Sheets/Slides, hệ thống đã có version history nên việc sử dụng `v1.0`, `v2.0` trong tên file không phải lúc nào cũng cần thiết\. Nên phân biệt giữa **quản lý phiên bản thủ công đối với file tải lên** và **lịch sử phiên bản của tài liệu cloud**\.

Phần phân quyền đang gọi **Restricted là “chế độ chuẩn mực”**\. Nên chuyển sang nguyên tắc **least privilege – cấp quyền tối thiểu cần thiết theo mục đích sử dụng**\. Restricted phù hợp với nhiều tài liệu nội bộ, nhưng `Anyone with the link` ở quyền Viewer vẫn có thể phù hợp với tài liệu công khai hoặc tài liệu cần phổ biến rộng\. Google Drive cho phép lựa chọn Viewer, Commenter và Editor tùy loại file/thư mục và bối cảnh chia sẻ\.

Mô tả về quyền **Viewer, Commenter và Editor** cần phân biệt rõ hơn giữa **file và folder**\. Với folder, Editor có thể thêm, di chuyển hoặc xóa file; Commenter và Viewer cũng có hành vi khác với khi làm việc trên tài liệu Docs/Sheets/Slides\. Việc diễn giải chung cho mọi loại tài nguyên có thể khiến người học hiểu rằng quyền hoạt động giống hệt nhau trong mọi trường hợp\.

Phần “bảo mật nâng cao ngăn chặn rò rỉ tài nguyên” cần điều chỉnh thuật ngữ\. Tùy chọn hạn chế download, print và copy chỉ làm giảm một số khả năng thao tác trong nền tảng; Google lưu ý rằng cơ chế này **không thể ngăn người nhận chia sẻ nội dung bằng những cách khác**\. Vì vậy, nên gọi đây là **biện pháp kiểm soát chia sẻ và hạn chế thao tác**, không nên mô tả như một cơ chế chống rò rỉ hoàn toàn\.

Câu mô tả rằng khi tắt quyền Editor thay đổi quyền thì **“chỉ chủ sở hữu mới có quyền quyết định ai được vào thư mục”** cũng nên diễn đạt có điều kiện hơn, bởi quyền truy cập còn phụ thuộc cấu trúc thư mục cha, quyền kế thừa và chính sách của tài khoản tổ chức\. Google hiện áp dụng mô hình quyền kế thừa trong folder, do đó quyền ở cấp cha có thể ảnh hưởng tới file và thư mục con\.

Phần **Transfer ownership** cần bổ sung giới hạn sử dụng\. Với tài khoản Google Workspace của tổ chức/trường học, quyền sở hữu thường chỉ có thể chuyển cho người trong cùng tổ chức; việc chuyển quyền còn phụ thuộc loại tài khoản và chính sách quản trị\. Không nên trình bày như một thao tác luôn khả dụng cho mọi tài khoản\.

Nội dung tìm kiếm trong Google Drive nên điều chỉnh câu “Google Drive tự động quét từ khóa trong PDF và hình ảnh”\. Nên diễn đạt theo hướng: Drive có thể tìm kiếm **nội dung trong các file mà người dùng có quyền truy cập**, bao gồm cả một số văn bản được nhận diện trong PDF và hình ảnh\. Việc mô tả chi tiết cơ chế OCR không cần thiết trong môn học này\.

Case chia sẻ thư mục bằng quyền Editor hiện kết luận **“tuyệt đối không chia sẻ quyền chỉnh sửa qua đường liên kết công khai”**\. Nên chuyển thành nguyên tắc quản trị rủi ro: chỉ sử dụng quyền Editor theo link khi bối cảnh cộng tác thực sự yêu cầu và phạm vi người nhận được kiểm soát phù hợp\. Đối với tài liệu nội bộ hoặc có dữ liệu quan trọng, ưu tiên chia sẻ cho tài khoản cụ thể\.

Phần chuyển giao tài liệu cho giảng viên đang cho phép Viewer hoặc Commenter\. Nên xác định rõ mục đích:

- Viewer nếu giảng viên chỉ cần xem/chấm\.

- Commenter nếu cần phản hồi trực tiếp trên tài liệu\.

Không nên để hai lựa chọn như các phương án tương đương nếu quy trình đánh giá của môn học yêu cầu một hình thức cụ thể\.

Bảng phím tắt Google Drive cần được rà soát lại\. Google đã cập nhật hệ thống phím tắt trên Drive web; tài liệu hiện hành sử dụng các tổ hợp như `Alt + C` rồi `F/T/S/P` trên Windows/ChromeOS để tạo folder, Docs, Sheets hoặc Slides, không còn thống nhất với các phím `Shift + F/T/S/P` đang ghi trong học liệu\.

Phần tài liệu tham khảo cần kiểm tra khả năng truy xuất của các nguồn như **“The Human Element in Cloud Cybersecurity Breaches”** và **“File Management and Access Control Best Practices on Google Workspace”**\. Nếu không truy xuất được tài liệu gốc, nên thay bằng tài liệu chính thức của Google Workspace hoặc các chuẩn có thể kiểm chứng rõ ràng\.

---

## Lesson 2 – Họp trực tuyến \(Google Meet, Lark Meeting\)

Vấn đề cần điều chỉnh đầu tiên là **tên lesson có Google Meet và Lark Meeting nhưng nội dung thực tế gần như chỉ triển khai Google Meet**\. Toàn bộ phần chuẩn bị cuộc họp, Host Controls, chia sẻ màn hình, Raise Hand và quy trình điều phối đều dựa trên Google Meet\.

Nếu giữ tên lesson hiện tại, cần bổ sung một phần riêng về Lark Meeting, tối thiểu gồm:

**Lark Calendar → tạo cuộc họp → chia sẻ màn hình/tài liệu → Magic Share → quyền host → chat → phụ đề/transcript → Lark Minutes\.**

Lark hiện nhấn mạnh Magic Share, cộng tác trực tiếp trên tài liệu trong cuộc họp, transcript và Lark Minutes như các đặc trưng quan trọng của hệ sinh thái meeting\.

Phần Google Meet đang mô tả một số tính năng như thể khả dụng đồng nhất cho mọi người dùng\. Trong thực tế, khả năng sử dụng một số chức năng phụ thuộc **loại tài khoản, edition Google Workspace và thiết lập của quản trị viên**\. Do đó nên bổ sung chú thích: một số tính năng nâng cao có thể phụ thuộc gói dịch vụ hoặc chính sách tổ chức\.

Phần Waiting Room hiện mô tả rằng khi bật Host Management, người ngoài tổ chức sẽ phải chờ ở phòng chờ\. Cần tách rõ hai khái niệm: **Host Management** và **Waiting Room** là các thiết lập liên quan nhưng không đồng nhất\. Google Meet hiện cho phép cấu hình Waiting Room riêng từ Calendar/Meet; hành vi vào phòng còn phụ thuộc loại cuộc họp và access settings\.

Phần Host Controls ghi người chủ trì có thể **“tắt micro toàn thể”** và kiểm soát việc người tham gia bật micro/camera\. Nội dung này nên được mô tả theo đúng khái niệm hiện tại của Google là **audio lock, video lock và host management**, tránh dùng cách diễn đạt khiến người học hiểu host có toàn quyền bật/tắt thiết bị của người khác theo mọi chiều\.

Phần chia sẻ màn hình đang gọi **A Tab là “khuyến nghị hàng đầu”, “tối ưu nhất” và “bảo mật tuyệt đối”**\. Nên điều chỉnh theo hướng phụ thuộc bối cảnh:

- Tab phù hợp khi trình chiếu nội dung web/video và muốn giới hạn phạm vi chia sẻ\.

- Window phù hợp khi cần thao tác trong một ứng dụng cụ thể\.

- Entire screen phù hợp khi cần chuyển đổi giữa nhiều ứng dụng\.

Không nên sử dụng “bảo mật tuyệt đối”, bởi nội dung trong tab vẫn có thể chứa thông tin nhạy cảm và người dùng vẫn có thể chia sẻ nhầm tab\.

Phần mô tả **Whiteboard/Jam** cần cập nhật\. Jamboard đã được Google ngừng cung cấp như một sản phẩm cộng tác độc lập, nên không nên tiếp tục dạy “mở Whiteboard/Jam” như một tính năng chuẩn của Google Meet hiện tại\. Phần này cần thay bằng công cụ whiteboard đang được trường lựa chọn hoặc chuyển thành nguyên tắc chung: sử dụng công cụ bảng trắng bên thứ ba khi cần brainstorming\.

Phần Raise Hand và phím tắt `Ctrl + Alt + H` trên Windows hiện phù hợp với tài liệu chính thức\. Tuy nhiên, nên ghi rõ phím tắt khác nhau giữa Windows/ChromeOS và macOS để tránh xem một tổ hợp là mặc định cho mọi thiết bị\.

Quy trình họp hiện tập trung khá nhiều vào thao tác kỹ thuật nhưng chưa nhấn mạnh đủ **khi nào nên tổ chức họp và khi nào nên sử dụng hình thức cộng tác không đồng bộ**\. Đây là nội dung quan trọng đối với năng lực làm việc số\.

Nên bổ sung nguyên tắc:

> Nếu nội dung chỉ cần cập nhật tiến độ, chia sẻ tài liệu hoặc thu thập ý kiến đơn giản, có thể sử dụng Docs/Chat/Task thay vì tổ chức cuộc họp\.
> 
> 

Họp trực tuyến nên được sử dụng khi cần **trao đổi hai chiều, ra quyết định, giải quyết vấn đề hoặc phối hợp nội dung phức tạp**\.

Phần agenda hiện chỉ tập trung vào danh sách nội dung và thời lượng\. Nên bổ sung **mục tiêu cuộc họp và kết quả cần đạt**, vì một cuộc họp hiệu quả không chỉ cần agenda mà cần xác định rõ: cuộc họp nhằm thông báo, thảo luận hay ra quyết định\.

Phần biên bản họp hiện mới mô tả “thư ký mở Google Docs để ghi chú”\. Nên nâng cấp thành cấu trúc:

**Decision – Action item – Owner – Deadline\.**

Đây là phần quan trọng để biến nội dung họp thành đầu việc thực tế\.

Nếu bổ sung Lark, có thể liên hệ Lark Minutes hoặc AI Meeting Notes để minh họa việc tự động tạo transcript/tóm tắt\. Tuy nhiên, cần lưu ý Lark AI Meeting Notes là tính năng phụ thuộc gói/add\-on và kết quả do AI tạo cần được người dùng kiểm tra trước khi sử dụng làm biên bản chính thức\.

Phần “mặc định tắt micro và chỉ bật khi được mời phát biểu” nên được trình bày như **quy tắc phù hợp với cuộc họp đông người hoặc môi trường có nhiều tiếng ồn**, không nên áp dụng như chuẩn chung cho mọi cuộc họp\. Với cuộc họp nhóm nhỏ 3–5 người, việc trao đổi tự nhiên có thể không cần cơ chế Raise Hand hoặc chờ được mời\.

Tương tự, việc “luôn ưu tiên chia sẻ một tab” nên chuyển thành lựa chọn dựa trên nội dung trình bày và yêu cầu bảo vệ thông tin\.

# SESSION 09 – THỰC HÀNH TỔNG HỢP

### Cần làm rõ mục tiêu “tích hợp công cụ” của bài thực hành

Session 09 được xác định là bài thực hành tổng hợp nhằm đánh giá năng lực **Cross\-tool Integration**, tuy nhiên các nhiệm vụ hiện vẫn chủ yếu được triển khai theo cách hoàn thành ba sản phẩm riêng biệt: bảng tính, văn bản và bài trình chiếu, sau đó đưa vào cùng một thư mục cloud\. 

Mức độ “tích hợp” hiện mới thể hiện rõ nhất ở việc sao chép danh sách VIP từ bảng tính sang tài liệu Word/Docs và sử dụng dữ liệu tài trợ để tạo biểu đồ trong slide\.

Nên tăng sự liên kết giữa ba sản phẩm theo một chuỗi xử lý thống nhất:

**Dữ liệu khách mời → phân tích trên bảng tính → sử dụng kết quả trong báo cáo → trực quan hóa kết quả trong slide → đóng gói và chia sẻ toàn bộ hồ sơ\.**

Như vậy Session 09 sẽ thực sự đánh giá được quá trình chuyển đổi dữ liệu thành thông tin và sản phẩm quản trị, thay vì chỉ kiểm tra ba nhóm kỹ năng độc lập\.

---

### Bối cảnh sự kiện phù hợp nhưng dữ liệu đang được để sinh viên tự tạo hoàn toàn

Giai đoạn 1 yêu cầu người học tự tạo danh sách 20 khách mời với các trường Họ tên, Nhóm khách hàng và Kinh phí tài trợ\. \(thanhngoctng\.github\.io\)

Nếu mỗi sinh viên tự tạo dữ liệu khác nhau, việc đánh giá độ chính xác của Filter, biểu đồ và các sản phẩm tích hợp sẽ khó thống nhất\.

Nên cung cấp một **bộ dữ liệu nguồn chung** hoặc ít nhất một khung dữ liệu chuẩn, trong đó các giá trị được thiết kế để sinh viên thực hiện được:

- Phân loại VIP/Tiêu chuẩn\.

- Lọc dữ liệu\.

- Tổng hợp tài trợ\.

- Tính tỷ trọng\.

- Xây dựng biểu đồ\.

- Đưa kết quả vào báo cáo và slide\.

Cách này sẽ làm tăng độ tin cậy của việc chấm bài\.

---

### Yêu cầu “Table – Ctrl \+ T” chưa thống nhất giữa Excel và Google Sheets

Bài hiện cho phép sử dụng **Excel / Sheets** nhưng lại yêu cầu:

> “Chuyển đổi vùng dữ liệu sang đối tượng Bảng dữ liệu chuẩn \(Table – Ctrl \+ T\)\.” 
> 
> 

`Ctrl + T` là thao tác quen thuộc trong Microsoft Excel, nhưng Google Sheets sử dụng cơ chế khác\. Google Sheets hiện có tính năng **Convert to table**, thực hiện từ `Format → Convert to table`; phím tắt được Google công bố là `Ctrl + Alt + T` trên Windows/Linux và `Cmd + Option + T` trên macOS\.

Do đó, nếu tiếp tục cho phép cả Excel và Google Sheets, nên viết yêu cầu ở mức năng lực:

> “Chuyển vùng dữ liệu thành bảng có cấu trúc bằng chức năng Table hoặc công cụ tương đương của nền tảng đang sử dụng\.”
> 
> 

Sau đó cung cấp hướng dẫn riêng cho từng công cụ\.

---

### Nội dung bảng tính đang đơn giản hơn so với năng lực đã học ở Session 04–05

Phần spreadsheet hiện chỉ yêu cầu tạo dữ liệu, chuyển Table và Filter danh sách VIP\. \(thanhngoctng\.github\.io\)

Trong khi Session 04–05 đã bao gồm các nội dung như công thức, hàm tra cứu, tham chiếu tuyệt đối, Data Validation và Conditional Formatting, bài tổng hợp cuối môn chưa khai thác lại các năng lực này\.

Có thể bổ sung một số yêu cầu vừa phải như:

- Data Validation cho nhóm khách hàng\.

- `SUM` hoặc `SUMIF` để tính tổng tài trợ\.

- Tính tổng tài trợ của nhóm VIP\.

- Tính tỷ trọng VIP/Tiêu chuẩn\.

- Conditional Formatting để nhận diện các khoản tài trợ lớn\.

Không nhất thiết phải đưa toàn bộ kiến thức đã học, nhưng bài tổng hợp nên kiểm tra ít nhất một số năng lực cốt lõi của phần bảng tính\.

---

### Khái niệm “Kinh phí tài trợ” cần được làm rõ về mặt nghiệp vụ

Hiện trường dữ liệu được gọi là **“Kinh phí tài trợ”**, nhưng chưa rõ đây là số tiền doanh nghiệp tài trợ cho sự kiện hay ngân sách doanh nghiệp dự kiến chi cho từng khách hàng\.

Điều này ảnh hưởng trực tiếp đến biểu đồ “cơ cấu kinh phí tài trợ” ở phần slide\.

Nên xác định rõ ý nghĩa nghiệp vụ của biến, chẳng hạn:

> “Giá trị tài trợ dự kiến từ từng khách hàng/doanh nghiệp tham gia\.”
> 
> 

Hoặc:

> “Ngân sách chăm sóc dành cho từng nhóm khách hàng\.”
> 
> 

Nếu không làm rõ, dữ liệu có thể được hiểu theo nhiều cách khác nhau\.

---

### Phần Word/Docs yêu cầu “02 trang nội dung” chưa phù hợp với yêu cầu mục lục tự động

Bài yêu cầu báo cáo gồm đúng **02 trang nội dung**, đồng thời phải sử dụng Heading 1, Heading 2 và tạo mục lục tự động ở đầu tài liệu\. 

Với một tài liệu chỉ khoảng hai trang, mục lục tự động có giá trị ứng dụng tương đối hạn chế và dễ làm bài tập mang tính thao tác hơn là giải quyết nhu cầu thực tế\.

Có thể điều chỉnh thành:

> “Báo cáo ngắn khoảng 3–5 trang, có cấu trúc nhiều mục và mục lục tự động\.”
> 
> 

Hoặc nếu muốn giữ bài ngắn, có thể bỏ yêu cầu mục lục và tập trung vào Heading, bảng và bố cục báo cáo\.

---

### “Trang 1 – Trang 2” nên chuyển thành cấu trúc nội dung thay vì cố định theo số trang

Yêu cầu hiện quy định:

- Trang 1: Kế hoạch tổng thể\.

- Trang 2: Danh mục khách VIP\. 

Nên quy định theo **phần nội dung** thay vì số trang cụ thể, bởi độ dài thực tế còn phụ thuộc font, bảng, margin và nội dung sinh viên trình bày\.

Có thể chuyển thành:

1. Kế hoạch tổng thể sự kiện\.

2. Danh sách và phân tích khách mời VIP\.

3. Tổng hợp tài trợ hoặc đề xuất tổ chức\.

Cách này phù hợp hơn với tư duy xây dựng tài liệu\.

---

### “Nhúng bảng dữ liệu” hiện chưa thể hiện đúng mức độ tích hợp dữ liệu

Bài yêu cầu sao chép danh sách VIP từ bảng tính và “nhúng” vào Word/Docs\. \(thanhngoctng\.github\.io\)

Cần phân biệt rõ giữa:

- Sao chép và dán dữ liệu tĩnh\.

- Liên kết dữ liệu\.

- Nhúng đối tượng\.

- Chèn bảng như nội dung độc lập\.

Nếu chỉ Copy/Paste thì nên dùng thuật ngữ **“chèn bảng dữ liệu”** thay vì “nhúng”, vì “embedding” thường hàm ý mối liên hệ kỹ thuật sâu hơn\.

Nếu muốn đúng tinh thần cross\-tool integration, có thể yêu cầu sinh viên:

> Chèn bảng VIP từ spreadsheet vào báo cáo và đảm bảo nội dung được trình bày thống nhất với dữ liệu nguồn\.
> 
> 

Không nhất thiết phải yêu cầu liên kết động nếu hai nền tảng không hỗ trợ giống nhau\.

---

### Phần bài trình chiếu đang quá ngắn để đánh giá đầy đủ năng lực Session 06–07

Giai đoạn 3 chỉ yêu cầu **03 slide** tóm tắt kế hoạch và một biểu đồ\. 

Với ba slide, khá khó đánh giá đầy đủ các nội dung đã học như cấu trúc thông tin, visual hierarchy, theme/layout, tính nhất quán và storytelling\.

Có thể tăng thành khoảng **4–5 slide**, ví dụ:

1. Tổng quan sự kiện\.

2. Cơ cấu khách hàng\.

3. Cơ cấu tài trợ\.

4. Kế hoạch triển khai\.

5. Kết luận/đề xuất\.

Quy mô này vẫn phù hợp với thời lượng thực hành nhưng phản ánh tốt hơn năng lực thiết kế bài thuyết trình\.

---

### Yêu cầu biểu đồ chưa quy định dữ liệu nào được sử dụng

Bài yêu cầu biểu đồ **Column Chart hoặc Pie Chart phản ánh cơ cấu kinh phí tài trợ**, nhưng chưa xác định cơ cấu theo tiêu chí nào\. 

Có thể là:

- Theo từng khách hàng\.

- Theo nhóm VIP/Tiêu chuẩn\.

- Theo mức tài trợ\.

- Theo một nhóm phân loại khác\.

Nên quy định rõ dữ liệu đầu vào cho biểu đồ, chẳng hạn:

> “Tổng hợp tổng giá trị tài trợ theo nhóm VIP và Tiêu chuẩn, sau đó lựa chọn biểu đồ phù hợp để trực quan hóa cơ cấu\.”
> 
> 

Như vậy sinh viên phải thực hiện đúng chuỗi:

**Dữ liệu → tổng hợp → biểu đồ → diễn giải\.**

---

### Không nên bắt buộc Column Chart hoặc Pie Chart nếu mục tiêu là đánh giá năng lực lựa chọn biểu đồ

Nếu muốn đánh giá năng lực trực quan hóa dữ liệu, việc cho sẵn hai loại biểu đồ làm giảm khả năng lựa chọn công cụ phù hợp\.

Có thể chuyển yêu cầu thành:

> “Lựa chọn loại biểu đồ phù hợp để thể hiện cơ cấu hoặc mức đóng góp tài trợ, kèm tiêu đề và nhãn cần thiết\.”
> 
> 

Sau đó rubric đánh giá **mức độ phù hợp giữa loại biểu đồ và thông điệp**\.

---

### Cần thống nhất định dạng sản phẩm với công cụ được phép sử dụng

Session 09 cho phép:

- Excel / Sheets\.

- Word / Docs\.

- PowerPoint / Slides\.

Nhưng tên file bắt buộc lại là `.xlsx`, `.docx`, `.pptx`\. 

Nếu sinh viên sử dụng Google Sheets, Docs hoặc Slides, họ phải xuất file sang định dạng Microsoft Office\. Quá trình này có thể làm thay đổi một số định dạng hoặc tính năng\.

Nên chọn một trong hai hướng:

**Hướng 1:** sử dụng bộ Microsoft Office và nộp `.xlsx/.docx/.pptx`\.

**Hướng 2:** cho phép Google Workspace và yêu cầu nộp link file gốc, kèm PDF hoặc bản export khi cần\.

Không nên vừa đánh giá thao tác trên nền tảng cloud vừa bắt buộc định dạng Microsoft nếu không có lý do cụ thể\.

---

### Google Drive và OneDrive chưa có cùng mô hình quyền chia sẻ

Giai đoạn 4 cho phép sử dụng **Google Drive hoặc OneDrive**, nhưng lại yêu cầu phân quyền `Commenter` hoặc `Viewer`\.

Google Drive hiện hỗ trợ Viewer, Commenter và Editor đối với tài nguyên được chia sẻ\.

Trong khi đó, OneDrive chủ yếu sử dụng các mức **Can view/Can edit** đối với file và folder trong cơ chế chia sẻ thông thường\.

Vì vậy, nếu cho phép cả hai nền tảng, không nên yêu cầu cùng một tên role\.

Có thể viết:

> “Cấp cho giảng viên quyền xem hoặc nhận xét phù hợp với khả năng của nền tảng, không cấp quyền chỉnh sửa nội dung\.”
> 
> 

---

### Cụm “phân quyền bảo mật đám mây” nên điều chỉnh thuật ngữ

Phần này chủ yếu đánh giá **access permission và sharing**, chưa phải toàn bộ phạm vi cloud security\.

Nên đổi tên thành:

> **“Tổ chức hồ sơ và cấu hình quyền truy cập trên nền tảng đám mây\.”**
> 
> 

Cách gọi này phản ánh đúng năng lực được đánh giá hơn\.

---

### 30% điểm cho “tích hợp công cụ và phân quyền” cần tách thành các tiêu chí rõ ràng

Hiện phần cuối chiếm **30% tổng điểm**, nhưng đang gộp hai năng lực khác nhau:

- Tích hợp dữ liệu giữa các công cụ\.

- Cấu hình sharing/permission\. 

Nên tách để tránh trường hợp sinh viên chỉ thực hiện đúng quyền chia sẻ nhưng vẫn nhận tỷ trọng điểm tương đối lớn\.

Ví dụ:

- Tích hợp dữ liệu giữa Spreadsheet → Document → Presentation: 20%\.

- Tổ chức file và quyền truy cập cloud: 10%\.

Cách này phản ánh tốt hơn mục tiêu “Thực hành tổng hợp”\.

---

### Rubric hiện mới có trọng số, chưa có mô tả mức độ đạt

Khung rubric hiện mới gồm bốn nhóm năng lực và tỷ trọng phần trăm\. \(thanhngoctng\.github\.io\)

Nên bổ sung các tiêu chí quan sát được cho từng nhóm\.

Ví dụ đối với bảng tính:

- Dữ liệu đúng cấu trúc\.

- Filter đúng\.

- Công thức/tổng hợp đúng\.

- Không có dữ liệu nhập sai kiểu\.

Đối với báo cáo:

- Heading đúng cấu trúc\.

- Bảng VIP đúng với dữ liệu nguồn\.

- Mục lục hoạt động\.

- Bố cục nhất quán\.

Đối với slide:

- Nội dung phù hợp dữ liệu\.

- Biểu đồ chính xác\.

- Thông điệp rõ ràng\.

- Thiết kế nhất quán\.

Đối với cloud:

- Cấu trúc thư mục đúng\.

- Tên file đúng\.

- Link truy cập hoạt động\.

- Quyền chia sẻ phù hợp\.

---

### Cần bổ sung yêu cầu kiểm tra sự nhất quán giữa ba sản phẩm

Đây là nội dung rất quan trọng đối với một bài **Cross\-tool Integration** nhưng hiện chưa được nêu trong rubric\.

Ví dụ:

- Danh sách VIP trong Word/Docs phải trùng với kết quả lọc trong Spreadsheet\.

- Tổng tài trợ trên slide phải trùng với dữ liệu bảng tính\.

- Số liệu trong biểu đồ phải khớp với bảng nguồn\.

- Tên sự kiện và các thông tin chính phải nhất quán giữa báo cáo và slide\.

Nên đưa tiêu chí **Data consistency / Cross\-document consistency** vào rubric\.

Đây chính là năng lực giúp phân biệt Session 09 với ba bài thực hành độc lập trước đó\.



