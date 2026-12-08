# (câu_đầu, câu_cuối, cỡ cảnh, hình ảnh, chuyển động, máy quay, âm thanh)
SHOTS = [
# 1 Hook
(1,1,"Toàn","Phố tỉnh lẻ Nga nắng đẹp, Bê-li-cốp đi giày cao su, cầm ô, áo bông","Bước đi","Lia theo","Bước chân, chim"),
(2,3,"Cận","Chiếc ô trong bao, chiếc đồng hồ trong bao","Đồng hồ tích tắc","Đẩy chậm","Tiếng đồng hồ"),
(4,4,"Cận","Con dao nhíp chui vào bao nhỏ, bút chì","Dao trượt vào bao","Cố định","Click"),
(5,5,"Toàn","Thị trấn nhỏ, người dân nép sau cửa sổ nhìn Bê-li-cốp","Người nép","Kéo lùi","Không"),
(6,7,"Trung","Quan tài như chiếc hộp, gương mặt mãn nguyện","Nến lay","Đẩy chậm","Không"),
(8,8,"Chèn chữ","Tựa NGƯỜI TRONG BAO, chân dung Bê-li-cốp","Chữ hiện","Kéo lùi","Không"),
(9,9,"Trung","Nhiều người bình thường, mỗi người có bóng một cái bao","Bao hiện dần","Cố định","Không"),
# 2 Tác giả
(10,11,"Toàn","Bản đồ: từ Việt Nam sang nước Nga, mũi tên","Mũi tên bay","Bay vào","Không"),
(12,12,"Trung","Thành phố cảng Ta-gan-rốc, tàu buồm, năm 1860–1904","Sóng","Cố định","Nước, chim biển"),
(13,14,"Trung","Bàn làm việc: ống nghe bác sĩ và cây bút, hai trái tim nhỏ","Bút viết","Đẩy chậm","Lật giấy"),
(15,17,"Toàn","Ba cuốn sách nhỏ: bộ ba nhỏ, cuốn đầu sáng lên","Sách sáng","Cố định","Lật giấy"),
# 3 Tóm tắt 1
(18,19,"Toàn","Kho thóc ở rìa làng lúc chạng vạng, hai người đi săn","Đi vào","Bay vào","Dế, đêm"),
(20,20,"Trung","I-van (gầy, ria dài, mũ thợ săn) và Bu-rơ-kin (hói, râu đen dài) nằm trên cỏ khô","Thở","Cố định","Dế"),
(21,23,"Trung","Bà Mav-ra trùm khăn đứng trong cửa nhà, không bước ra ngoài; đường xe lửa xa xa","Bà lùi vào","Cố định","Gió"),
(24,25,"Trung","Con ốc thu vào vỏ; Bu-rơ-kin kể chuyện","Ốc thu vào","Đẩy chậm","Dế"),
# 4 Tóm tắt 2
(26,27,"Toàn","Bê-li-cốp đi giữa phố nắng, giày cao su, ô, áo bành tô","Bước đi","Lia theo","Bước chân"),
(28,28,"Trung","Ô, đồng hồ, dao nhíp, mỗi thứ một bao, xếp hàng","Bao đóng lại","Cố định","Click"),
(29,30,"Cận","Mặt Bê-li-cốp sau cổ áo dựng, kính râm, bông nhét tai","Chớp mắt","Đẩy chậm","Không"),
(31,31,"Toàn","Xe ngựa kéo mui kín, Bê-li-cốp ngồi trong","Xe chạy","Lia theo","Vó ngựa"),
(32,32,"Trung","Bê-li-cốp bị bọc trong một cái bao xám lớn","Bao khép","Kéo lùi","Không"),
# 5 Bình phẩm 1
(33,35,"Trung","Danh sách đồ vật hiện lần lượt: ô, đồng hồ, dao nhíp, giày, áo","Lần lượt hiện","Cố định","Không"),
(36,36,"Trung","Chữ BAO lặp lại ngày càng to, bọc lấy hình người","Chữ to dần","Đẩy chậm","Không"),
(37,38,"Toàn","Bậc thang tăng tiến: vật dụng, khuôn mặt, suy nghĩ, cuộc đời","Bậc sáng dần","Bay lên","Không"),
(39,40,"Trung","Mặt cười chuyển thành mặt rợn","Đổi nét","Cố định","Không"),
(41,42,"Trung","Sê-khốp (hình bóng, không chân dung) với dòng chữ: ngắn gọn là chị em của tài năng","Bút viết","Cố định","Không"),
# 6 Tóm tắt 3
(43,46,"Trung","Bê-li-cốp ôm sách tiếng Hy Lạp như ôm chiếc ô, cột đền cổ phía sau","Gió","Đẩy chậm","Lật giấy"),
(47,48,"Trung","Thông tư CẤM được đóng dấu, Bê-li-cốp gật gù hài lòng","Dấu đóng","Cố định","Đóng dấu"),
(49,49,"Trung","Tấm biển CLB KỊCH, PHÒNG ĐỌC SÁCH; Bê-li-cốp lắc đầu","Lắc đầu","Cố định","Không"),
(50,51,"Chèn chữ","Bong bóng chữ: nhỡ lại xảy ra chuyện gì thì sao?","Chữ rung","Đẩy chậm","Không"),
# 7 Tóm tắt 4
(52,53,"Toàn","Phòng hội đồng: giáo viên mệt mỏi, Bê-li-cốp đầu bàn","Ngáp","Lia ngang","Tiếng đồng hồ"),
(54,54,"Trung","Bê-li-cốp ngồi im trong phòng khách đồng nghiệp, đồng hồ quay","Kim quay","Cố định","Tiếng đồng hồ"),
(55,56,"Trung","Các thầy giáo và ông hiệu trưởng nép sau sách","Run","Cố định","Không"),
(57,59,"Toàn","Thị trấn: rèm kéo kín, sân khấu bỏ trống, bàn bài úp","Rèm khép","Kéo lùi","Không"),
(60,60,"Trung","Hàng ô vuông: miệng bị dán, thư bị khóa, sách đóng","Lần lượt khóa","Cố định","Click"),
# 8 Tóm tắt 5
(61,63,"Trung","Phòng ngủ chật như hộp, giường có màn, Bê-li-cốp trùm chăn","Chăn run","Đẩy chậm","Gió, đồng hồ"),
(64,64,"Trung","Gió đập cửa, lò sưởi kêu, cửa sổ đóng kín","Cửa rung","Cố định","Gió, cửa"),
(65,65,"Trung","Ông bếp A-pha-na-xi đứng khoanh tay ở cửa","Lắc đầu","Cố định","Không"),
(66,66,"Trung","Bóng kẻ trộm, bóng dao trên tường; Bê-li-cốp trong chăn","Bóng lớn dần","Đẩy chậm","Tim đập"),
(67,67,"Toàn","Sáng: Bê-li-cốp tái nhợt đến trường","Bước đi","Lia theo","Bước chân, chuông"),
# 9 Bình phẩm 2
(68,71,"Trung","Câu hỏi: vì sao cả thị trấn sợ một người? Hình Bê-li-cốp nhỏ, bóng khổng lồ","Bóng phình","Cố định","Không"),
(72,74,"Trung","Mỗi người tự kéo một cái bao lên người","Kéo bao","Cố định","Không"),
(75,75,"Toàn","Thị trấn: hàng trăm cái gật đầu im lặng, ai cũng trong bao","Gật đầu","Kéo lùi","Không"),
(76,77,"Trung","Mệnh lệnh trên cao nhỏ xíu, hàng trăm cái gật đầu bên dưới","Gật đầu","Cố định","Không"),
# 10 Tóm tắt 6
(78,79,"Trung","Cô-va-len-cô cao lớn, ngăm, áo sơ mi thêu, đứng ở cổng trường","Cười","Cố định","Chim"),
(80,81,"Trung","Va-ren-ca má hồng, áo vàng váy đỏ, hát","Hát, nhún","Đẩy chậm","Tiếng hát"),
(82,82,"Toàn","Hai chị em đi vào phố, nắng và hoa hướng dương tràn theo","Nắng lan","Lia theo","Tiếng hát, chim"),
# 11 Tóm tắt 7
(83,84,"Trung","Tiệc nhà hiệu trưởng: Bê-li-cốp cứng đờ cạnh Va-ren-ca, các bà xì xào","Xì xào","Cố định","Đám đông"),
(85,86,"Trung","Bê-li-cốp đặt ảnh Va-ren-ca lên bàn, đi dạo cùng cô","Đi dạo","Lia theo","Bước chân"),
(87,87,"Cận","Bê-li-cốp cân nhắc: cán cân lắc mãi","Cân lắc","Cố định","Tiếng đồng hồ"),
(88,88,"Trung","Cô-va-len-cô nhăn mặt nhìn Bê-li-cốp","Lắc đầu","Cố định","Không"),
# 12 Tóm tắt 8
(89,91,"Trung","Bức tranh biếm họa NGƯỜI ĐANG YÊU được chuyền tay","Giấy bay","Cố định","Lật giấy"),
(92,93,"Toàn","Hai chị em đạp xe vụt qua đường hàng bạch dương","Xe chạy","Lia theo","Chuông xe đạp, gió"),
(94,96,"Cận","Bê-li-cốp đứng sững dưới ô, mặt tái mét","Mặt tái","Đẩy nhanh","Tim đập"),
# 13 Tóm tắt 9
(97,99,"Trung","Phòng nhà Cô-va-len-cô: Bê-li-cốp giơ ngón tay khuyên răn","Giơ tay","Cố định","Không"),
(100,101,"Trung","Cô-va-len-cô đẩy Bê-li-cốp ngã lộn xuống cầu thang","Ngã","Cố định","Ngã, đánh"),
(102,103,"Trung","Va-ren-ca và hai bà khách ở cửa, cô cười ha ha","Cười","Cố định","Tiếng cười, cửa"),
(104,104,"Trung","Chữ HA HA HA bay quanh Bê-li-cốp ngồi dưới chân thang","Chữ bay","Đẩy chậm","Tiếng cười"),
# 14 Tóm tắt 10
(105,107,"Trung","Bê-li-cốp úp ảnh xuống, nằm trên giường có màn","Úp ảnh","Cố định","Không"),
(108,108,"Trung","Quan tài, gương mặt mãn nguyện, nến","Nến lay","Đẩy chậm","Không"),
(109,109,"Toàn","Đám tang dưới mưa: hàng người giày cao su, ô đen","Mưa rơi","Lia ngang","Mưa, bước chân"),
(110,111,"Toàn","Thị trấn sau đám tang: vẫn rèm kín, vẫn xám","Rèm lay","Kéo lùi","Mưa"),
# 15 Tóm tắt 11
(112,113,"Trung","Kho thóc: Bu-rơ-kin kết chuyện, I-van trằn trọc","Trở mình","Cố định","Dế"),
(114,115,"Trung","I-van ngồi dậy nói, bóng giấy tờ, quân bài bay quanh","Giấy bay","Đẩy chậm","Dế"),
(116,116,"Cận","I-van thốt lên: không thể sống mãi như thế được","Đứng dậy","Đẩy nhanh","Không"),
(117,118,"Toàn","Bu-rơ-kin quay mặt ngủ; I-van hút tẩu nhìn cánh đồng trăng","Khói tẩu","Kéo lùi","Dế, đêm"),
# 16 Bình phẩm 3
(119,120,"Trung","Bê-li-cốp dưới chân cầu thang, chữ HA HA","Chữ rung","Cố định","Tiếng cười"),
(121,122,"Trung","Va-ren-ca cười giữa nắng, hoa hướng dương","Cười","Cố định","Tiếng cười"),
(123,123,"Trung","Cái bao nứt vỡ dưới tiếng cười","Bao nứt","Đẩy chậm","Không"),
(124,125,"Toàn","Hai nửa: nắng, xe đạp, hướng dương bên trái; ô đen, giày cao su bên phải","Nắng lan sang","Cố định","Không"),
# 17 Bình phẩm 4
(126,128,"Trung","Quan tài như chiếc hộp có nắp, gương mặt mãn nguyện","Nắp khép","Đẩy chậm","Không"),
(129,130,"Trung","Chiếc ô đen khép kín trên nền xám","Ô khép","Cố định","Không"),
(131,131,"Toàn","Đám tang: những chiếc ô đen vẫn đi trên đường","Ô di chuyển","Lia ngang","Mưa"),
# 18 Bình phẩm 5
(132,133,"Trung","Chữ KIỂU BÊ-LI-CỐP; người hiện đại ôm ô","Chữ hiện","Cố định","Không"),
(134,135,"Trung","Nhà máy dập ra những người trong bao giống hệt nhau","Băng chuyền chạy","Cố định","Click"),
(136,136,"Trung","Bảng hai cột: CẤM = an toàn, TỰ DO = nguy hiểm","Chữ hiện","Cố định","Không"),
(137,139,"Toàn","Thị trấn bọc trong tấm bao xám khổng lồ","Bao phủ","Kéo lùi","Gió"),
# 19 Bình phẩm 6
(140,141,"Trung","Khung tranh: kho thóc, người kể và người nghe","Khung sáng","Cố định","Dế"),
(142,143,"Trung","Bu-rơ-kin quay mặt vào vách, gạt đi","Quay mặt","Cố định","Không"),
(144,145,"Cận","Hai khuôn mặt: một nhắm mắt ngủ, một mở mắt nhìn trăng","Trăng sáng","Đẩy chậm","Dế"),
(146,147,"Trung","Hai người trong kho, dấu hỏi giữa họ: mình là ai?","Dấu hỏi","Cố định","Dế"),
(148,149,"Trung","Câu chuyện được kể lại: bong bóng lời nói chuyền tay","Bong bóng bay","Cố định","Không"),
(150,150,"Toàn","Đám đông nhìn Bê-li-cốp, cười, rồi quay đi, ai cũng mang ô","Quay đi","Cố định","Đám đông"),
# 20 Bình phẩm 7
(151,151,"Toàn","Ba khung tranh: trống đình, chiếc ô, túp lều","Khung sáng","Cố định","Không"),
(152,154,"Trung","Trống thúc sưu bên trái, chiếc ô bên phải, người co lại","Trống nện","Cố định","Trống"),
(155,156,"Trung","Lão Hạc và Bê-li-cốp đứng hai bên","Thở","Cố định","Không"),
(157,157,"Chèn chữ","Câu hỏi: sống thế nào cho ra sống?","Chữ hiện","Đẩy chậm","Không"),
# 21 Bình phẩm 8
(158,160,"Trung","Đôi giày cao su cũ trong tủ kính bảo tàng","Bụi bay","Đẩy chậm","Không"),
(161,162,"Trung","Người hiện đại ngồi trong hộp kính, quanh là màn hình","Màn hình nhấp nháy","Cố định","Click"),
(163,164,"Trung","Cánh cửa cơ hội mở, người lùi lại; người im lặng trước điều sai","Cửa mở","Cố định","Cửa"),
(165,166,"Toàn","Người bước ra khỏi hộp kính vào đường phố nắng","Bước ra","Kéo lùi","Chim"),
# 22 Kết
(167,168,"Toàn","Đêm trăng, I-van thức nhìn cánh đồng","Trăng","Cố định","Dế"),
(169,170,"Trung","Ba chiếc bao: thay đổi, dị nghị, chính mình","Bao lắc","Cố định","Không"),
(171,172,"Toàn","Bình minh, cửa kho mở, I-van bước ra; chiếc ô bỏ lại trên cỏ","Bước đi","Kéo lùi","Gà gáy, chim sáng"),
]
