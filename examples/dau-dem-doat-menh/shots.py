# (câu_đầu, câu_cuối, cỡ cảnh, hình ảnh, chuyển động, máy quay, âm thanh)
# Nguyên tắc hình: không vẽ thi thể, máu, vết thương; chỉ gợi bằng tấm bạt xanh gấp, dây phong tỏa, cánh cửa, bóng tối.
SHOTS = [
# 1 Hook
(1,1,"Toàn","Công viên ven hồ sáng sớm có sương; tấm bạt xanh gấp trong bụi cây, dây phong tỏa","Sương trôi","Bay vào","Chim, gió, nước"),
(2,2,"Trung","Các cảnh sát đứng quanh, nhún vai","Gật đầu","Cố định","Đám đông"),
(3,4,"Trung","Reiko đứng nhìn mặt hồ, rồi nhìn tấm bạt","Quay đầu","Đẩy chậm","Nước"),
(5,5,"Toàn","Mặt hồ tối, bóng đáy hồ; dòng chữ Strawberry Night trên màn hình","Gợn nước","Đẩy chậm","Nước, tim đập"),
(6,6,"Cận","Cặp mắt trong bóng tối nhìn Reiko từ xa","Nhìn","Cố định","Tim đập"),
# 2 Giới thiệu
(7,8,"Toàn","Phố Tokyo đêm mưa, đèn neon, xe cộ","Mưa rơi","Lia ngang","Mưa, xe cộ"),
(9,10,"Trung","Bàn viết với manga, anime, cây bút; tên Honda Tetsuya 1969","Trang lật","Cố định","Lật giấy"),
(11,11,"Trung","Cuốn sách Strawberry Night năm 2006, bóng Reiko trên bìa","Sách xoay","Cố định","Không"),
(12,13,"Toàn","Chồng sách series Himekawa Reiko, chữ hơn một triệu bản, màn hình TV","Sách xếp chồng","Kéo lùi","Không"),
# 3 Cảnh báo
(14,16,"Chèn chữ","Biển cảnh báo: bạo lực, xâm hại tình dục","Đèn nháy","Cố định","Không"),
(17,18,"Chèn chữ","Biển SPOILER, cuốn sách khép và nút lưu video","Chữ hiện","Cố định","Không"),
# 4 Tóm tắt 1
(19,20,"Trung","Reiko 27 tuổi, cấp hiệu trung úy, tòa nhà Sở Cảnh sát Thủ đô","Gió","Đẩy chậm","Không"),
(21,22,"Toàn","Phòng làm việc tổ Himekawa: Kikuta, Ishikura, Yuda, Otsuka","Gật đầu","Lia ngang","Đám đông"),
(23,24,"Trung","Kikuta lặng lẽ nhìn Reiko; Otsuka cười hăng hái","Cười","Cố định","Không"),
(25,26,"Cận","Reiko đứng trước hiện trường, mắt sáng lên, tia trực giác","Lóe sáng","Đẩy nhanh","Không"),
# 5 Bình phẩm 1
(27,28,"Chèn chữ","Chữ TIỂU THUYẾT CẢNH SÁT trên nền tối, phù hiệu","Chữ hiện","Cố định","Không"),
(29,29,"Trung","Phòng họp ban chuyên án, nhiều tổ tranh giành bảng","Chỉ trỏ","Cố định","Đám đông"),
(30,30,"Trung","Hai lối: thang máy tinh hoa và cầu thang dài","Thang máy lên","Bay lên","Không"),
(31,31,"Trung","Reiko leo cầu thang dài, những người khác nhìn theo","Leo","Bay lên","Bước chân"),
(32,32,"Chèn chữ","Dấu hiệu ghi nhớ: hãy nhớ chi tiết này","Chữ hiện","Cố định","Không"),
# 6 Tóm tắt 2
(33,34,"Toàn","Công viên Mizumoto, bụi cây, tấm bạt xanh, dây phong tỏa","Gió","Lia theo","Chim, gió"),
(35,36,"Trung","Bác sĩ pháp y Kokuoku cầm sổ ghi chép, nói với Reiko","Gật đầu","Cố định","Lật giấy"),
(37,39,"Cận","Reiko nghĩ: sơ đồ đơn giản: hộp, mũi tên xuống nước","Mũi tên chìm","Đẩy chậm","Nước"),
(40,40,"Toàn","Mặt hồ tối, nhiều bóng xanh mờ dưới đáy","Gợn nước","Đẩy chậm","Nước, tim đập"),
# 7 Tóm tắt 3
(41,42,"Toàn","Thợ lặn dưới hồ, tấm bạt xanh thứ hai được kéo lên bờ","Kéo lên","Cố định","Nước, tiếng quát"),
(43,44,"Toàn","Ban chuyên án được lập: phòng họp đông người, bảng ghim ảnh","Người đi lại","Lia ngang","Đám đông"),
(45,45,"Trung","Gantetsu hút thuốc, cười nhếch mép","Khói thuốc","Đẩy chậm","Không"),
# 8 Bình phẩm 2
(46,47,"Trung","Hai nửa: Reiko trong ánh sáng ấm với dấu hỏi; Gantetsu trong bóng tối với xấp tiền","Ánh sáng lay","Cố định","Không"),
(48,50,"Trung","Reiko chạy liều lĩnh; Gantetsu kéo sợi dây ngầm","Chạy","Cố định","Không"),
(51,52,"Toàn","Nhiều con mắt khác nhau nhìn cùng một vùng tối","Mắt chớp","Kéo lùi","Không"),
# 9 Tóm tắt 4
(53,55,"Trung","Tổ Reiko ngồi họp, bảng có chữ STRAWBERRY NIGHT?","Dấu hỏi","Cố định","Không"),
(56,57,"Trung","Màn hình máy tính trong phòng tối, những ô chat ẩn danh, quả dâu tây đỏ","Chữ chạy","Đẩy chậm","Click"),
(58,58,"Trung","Hình bóng những người ngồi thành vòng tròn trong bóng tối, một ghế trống ở giữa","Ánh đèn lay","Cố định","Tim đập"),
(59,59,"Toàn","Mặt hồ đêm, những tấm bạt xanh dưới nước, dấu hỏi về số người mất tích","Gợn nước","Kéo lùi","Nước, đêm"),
# 10 Tóm tắt 5
(60,60,"Trung","Otsuka và Kitami đứng cạnh nhau, Kitami đeo kính, vest gọn","Bắt tay","Cố định","Không"),
(61,62,"Trung","Otsuka nhận phong bì từ người cung cấp tin trong hẻm mưa","Mưa rơi","Đẩy chậm","Mưa, bước chân"),
(63,64,"Cận","Otsuka quyết tâm, mắt nhìn thẳng","Gật đầu","Đẩy nhanh","Mưa"),
# 11 Tóm tắt 6
(65,67,"Toàn","Live house bỏ hoang ban đêm, Otsuka cầm điện thoại bước vào","Bước vào","Lia theo","Bước chân, đêm, cửa"),
(68,69,"Trung","Bên trong tối đen, một tia sáng lóe, phong bì rơi","Lóe sáng","Cố định","Tim đập"),
(70,71,"Toàn","Cánh cửa hé mở, vệt sáng đèn đường hắt vào hành lang (không thấy người)","Cửa hé dần","Đẩy chậm","Cửa, gió"),
(72,73,"Cận","Reiko nghe tin, ngồi sụp xuống","Cúi đầu","Đẩy chậm","Không"),
# 12 Bình phẩm 3
(74,76,"Trung","Đường gãy chia đôi khung: trái là cuộc săn, phải là nỗi đau","Đường gãy","Cố định","Không"),
(77,78,"Trung","Cánh cửa hé mở, ba vệt đánh dấu trên sàn như ba bước","Ánh sáng","Đẩy chậm","Không"),
(79,79,"Trung","Bàn tay chạm vào cánh cửa, vệt sáng lan ra","Cửa mở","Cố định","Cửa"),
(80,81,"Trung","Phù hiệu cảnh sát nằm cạnh bông hoa trắng","Hoa lay","Cố định","Không"),
# 13 Tóm tắt 7
(82,83,"Trung","Reiko đứng trong live house trống, nói với khoảng không","Đứng lặng","Đẩy chậm","Gió"),
(84,85,"Trung","Ký ức mờ: cô nữ sinh ngồi co ro, nữ cảnh sát Sata đặt tay lên vai","Tay đặt","Cố định","Không"),
(86,86,"Toàn","Phòng xử án: cô gái đứng ở bục, luật sư chỉ tay","Chỉ tay","Đẩy chậm","Không"),
(87,87,"Trung","Mũ cảnh sát của Sata đặt trên bàn; Reiko trẻ nắm chặt tay","Nắm tay","Cố định","Không"),
# 14 Bình phẩm 4
(88,90,"Trung","Reiko và cái bóng của cô gái 17 tuổi phía sau","Bóng lay","Cố định","Không"),
(91,91,"Trung","Hai bàn tay: một bàn tay lớn đưa ra, một bàn tay nhỏ nắm lấy","Nắm tay","Đẩy chậm","Không"),
(92,94,"Trung","Hai người phụ nữ đứng cạnh nhau trong ánh sáng ấm","Ánh sáng","Cố định","Không"),
# 15 Tóm tắt 8
(95,96,"Trung","Gantetsu đặt xấp tiền lên bàn quán bar tối","Đặt tiền","Cố định","Tiền"),
(97,97,"Trung","Reiko trước bảng ghim ảnh, sợi chỉ đỏ","Chỉ nối","Đẩy chậm","Không"),
(98,99,"Trung","Hai con đường hội tụ về một điểm có dấu hỏi","Đường nối","Cố định","Không"),
# 16 Tóm tắt 9
(100,101,"Trung","Kitami đứng một mình trong bộ vest, bóng đổ dài","Kính lóe","Đẩy chậm","Tim đập"),
(102,102,"Trung","Kitami cầm điện thoại, đêm hôm đó","Gọi điện","Cố định","Không"),
(103,104,"Trung","Căn phòng tối: Reiko bị còng tay, Kitami cầm súng","Đèn lay","Cố định","Tim đập"),
(105,107,"Trung","Bóng cô gái gầy xuất hiện ở cửa: F","Bước vào","Đẩy chậm","Cửa, đêm"),
# 17 Tóm tắt 10
(108,109,"Trung","Hai bóng phụ nữ soi gương: Reiko và F","Gương lay","Cố định","Không"),
(110,111,"Trung","Yukari ngồi ôm gối trong phòng bệnh trắng","Run","Cố định","Không"),
(112,113,"Trung","Yukari và cô bạn thân cười bên nhau, rồi một bên tắt màu","Tắt màu","Cố định","Không"),
(114,115,"Trung","Kitami đưa tay ra cho Yukari trong bóng tối; hai bóng phụ nữ quay lưng","Đưa tay","Kéo lùi","Không"),
# 18 Tóm tắt 11
(116,117,"Toàn","Ioka lẽo đẽo bám theo Reiko trên phố đêm","Đi theo","Lia theo","Bước chân, đêm"),
(118,119,"Trung","Ioka và Gantetsu xông vào, đèn pin rọi","Xông vào","Cố định","Cửa, bước chân chạy, tiếng quát"),
(120,122,"Trung","Hỗn loạn: F lao về phía Kitami; tia sáng lóe","Lao tới","Cố định","Tiếng quát"),
(123,125,"Toàn","Rạng sáng, xe cảnh sát trước tòa nhà, Reiko khoác áo đứng nhìn","Đèn xe nhấp nháy","Kéo lùi","Xe cộ, gió"),
(126,126,"Toàn","Thành phố Tokyo hàng triệu ánh đèn, những ô cửa sáng","Đèn nhấp nháy","Kéo lùi","Xe cộ"),
# 19 Bình phẩm 5
(127,128,"Trung","Gantetsu trong mưa, nửa mặt sáng nửa mặt tối","Khói thuốc","Cố định","Mưa"),
(129,131,"Trung","Xấp tiền hai triệu yên, và Gantetsu đá cửa xông vào","Cửa bật","Cố định","Tiền, cửa"),
(132,134,"Trung","Cán cân: một bên luật lệ, một bên công lý","Cân lắc","Cố định","Không"),
# 20 Bình phẩm 6
(135,136,"Trung","Kitami đứng trước phù hiệu cảnh sát, bóng đổ dài","Kính lóe","Đẩy chậm","Không"),
(137,137,"Trung","Kitami đứng trên đỉnh cầu thang, dưới là những người nhỏ bé","Kính lóe","Bay lên","Không"),
(138,139,"Trung","Bậc thang lập thể: tinh hoa, không tinh hoa, nam, nữ","Bậc sáng","Cố định","Không"),
(140,142,"Trung","Hai bậc thang song song: ngành cảnh sát và trong đầu kẻ giết người","Song song","Cố định","Không"),
# 21 Bình phẩm 7
(143,144,"Cận","Quả dâu tây đỏ trên đĩa trắng trong bóng tối","Ánh sáng","Đẩy chậm","Không"),
(145,147,"Trung","Những khuôn mặt vô cảm được chiếu sáng bởi màn hình xanh","Màn hình nháy","Cố định","Click"),
(148,149,"Trung","Năm 2006: điện thoại nắp gập; năm nay: điện thoại màn hình lớn","Đổi","Cố định","Click"),
(150,150,"Trung","Ngón tay lướt màn hình, những ô ảnh chạy qua","Lướt","Cố định","Click"),
(151,152,"Trung","Một người dừng lại, đặt điện thoại xuống, nhìn ra cửa sổ","Đặt xuống","Đẩy chậm","Không"),
# 22 Bình phẩm 8
(153,155,"Trung","Hình ảnh gương: Reiko một bên, F một bên","Gương lay","Cố định","Không"),
(156,157,"Trung","Sata đưa tay cho Reiko; Kitami đưa tay cho Yukari","Đưa tay","Cố định","Không"),
(158,160,"Trung","Một ranh giới mảnh giữa hai người, một bàn tay đặt đúng lúc","Ranh giới","Đẩy chậm","Không"),
# 23 Bình phẩm 9
(161,162,"Trung","Kệ sách: Tắt đèn, Người trong bao, Strawberry Night","Sách sáng","Cố định","Lật giấy"),
(163,163,"Toàn","Ba khung: cô gái trước tòa, cánh cửa hé mở, quả dâu tây","Khung sáng dần","Cố định","Không"),
(164,165,"Trung","Người bảo vệ và kẻ hủy diệt đứng hai bên dấu hỏi","Dấu hỏi","Cố định","Không"),
# 24 Kết
(166,167,"Toàn","Reiko đứng trên cầu nhìn thành phố lúc bình minh","Gió","Kéo lùi","Chim sáng, xe cộ"),
(168,170,"Trung","Bốn chân dung: Reiko, Otsuka, Gantetsu, F","Lần lượt hiện","Cố định","Không"),
(171,172,"Toàn","Thành phố sáng dần, đèn đường tắt; chữ Hẹn gặp lại","Đèn tắt","Kéo lùi","Chim sáng"),
]
